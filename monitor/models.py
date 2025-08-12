from django.db import models

class Host(models.Model):
    hostname = models.CharField(max_length=255, unique=True)
    last_seen = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.hostname

class ProcessSnapshot(models.Model):
    host = models.ForeignKey(Host, on_delete=models.CASCADE, related_name='snapshots')
    captured_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.host.hostname} @ {self.captured_at.isoformat()}"

class ProcessEntry(models.Model):
    snapshot = models.ForeignKey(ProcessSnapshot, on_delete=models.CASCADE, related_name='processes')
    pid = models.IntegerField(db_index=True)
    ppid = models.IntegerField(db_index=True)
    name = models.CharField(max_length=255)
    cmdline = models.TextField(blank=True)
    cpu_percent = models.FloatField(null=True, blank=True)
    memory_bytes = models.BigIntegerField(null=True, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=['snapshot', 'pid']),
        ]

    def __str__(self):
        return f"{self.name} ({self.pid})"
