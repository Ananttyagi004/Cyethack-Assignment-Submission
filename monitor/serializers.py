from rest_framework import serializers
from .models import ProcessEntry

class ProcessEntrySerializer(serializers.Serializer):
    pid = serializers.IntegerField()
    ppid = serializers.IntegerField()
    name = serializers.CharField(max_length=255)
    cmdline = serializers.CharField(allow_blank=True, required=False)
    cpu = serializers.FloatField(required=False, allow_null=True)
    memory = serializers.IntegerField(required=False, allow_null=True)

class ProcessUploadSerializer(serializers.Serializer):
    hostname = serializers.CharField(max_length=255)
    timestamp = serializers.DateTimeField(required=False)
    processes = ProcessEntrySerializer(many=True)
from rest_framework import serializers
from .models import ProcessEntry

class ProcessEntrySerializer(serializers.Serializer):
    pid = serializers.IntegerField()
    ppid = serializers.IntegerField()
    name = serializers.CharField(max_length=255)
    cmdline = serializers.CharField(allow_blank=True, required=False)
    cpu = serializers.FloatField(required=False, allow_null=True)
    memory = serializers.IntegerField(required=False, allow_null=True)

class ProcessUploadSerializer(serializers.Serializer):
    hostname = serializers.CharField(max_length=255)
    timestamp = serializers.DateTimeField(required=False)
    processes = ProcessEntrySerializer(many=True)
