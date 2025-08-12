from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import Host, ProcessSnapshot, ProcessEntry
from .serializers import ProcessUploadSerializer
from .authentication import AgentAPIKeyAuthentication

class ProcessUploadAPIView(APIView):
    authentication_classes = [AgentAPIKeyAuthentication]


    def post(self, request):
        serializer = ProcessUploadSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        hostname = serializer.validated_data['hostname']
        captured_at = serializer.validated_data.get('timestamp') or timezone.now()
        processes = serializer.validated_data['processes']

        host, _ = Host.objects.get_or_create(hostname=hostname)
        host.last_seen = timezone.now()
        host.save()

        snapshot = ProcessSnapshot.objects.create(host=host, captured_at=captured_at)

        entries = [
            ProcessEntry(
                snapshot=snapshot,
                pid=p['pid'],
                ppid=p['ppid'],
                name=p['name'],
                cmdline=p.get('cmdline', ''),
                cpu_percent=p.get('cpu', 0.0),
                memory_bytes=p.get('memory', 0)
            )
            for p in processes
        ]
        ProcessEntry.objects.bulk_create(entries)

        return Response({'status': 'ok', 'snapshot_id': snapshot.id}, status=status.HTTP_201_CREATED)

class HostsListAPIView(APIView):
    
    def get(self, request):
        hosts = Host.objects.all().order_by('-last_seen')
        out = [{'hostname': h.hostname, 'last_seen': h.last_seen} for h in hosts]
        return Response(out)

class LatestSnapshotAPIView(APIView):
    def get(self, request, hostname):
        try:
            host = Host.objects.get(hostname=hostname)
        except Host.DoesNotExist:
            return Response({'detail': 'host not found'}, status=status.HTTP_404_NOT_FOUND)

        snapshot = host.snapshots.order_by('-captured_at').first()
        if not snapshot:
            return Response({'detail': 'no snapshot'}, status=status.HTTP_404_NOT_FOUND)

        procs = snapshot.processes.all().values(
            'pid', 'ppid', 'name', 'cmdline', 'cpu_percent', 'memory_bytes'
        )
        return Response({
            'hostname': host.hostname,
            'captured_at': snapshot.captured_at,
            'processes': list(procs)
        })


from django.shortcuts import render

def latest_snapshot_html(request, hostname):
    return render(request, "process_tree.html", {"hostname": hostname})
