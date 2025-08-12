from django.contrib import admin
from .models import Host, ProcessSnapshot, ProcessEntry


@admin.register(Host)
class HostAdmin(admin.ModelAdmin):
    list_display = ("hostname", "last_seen")
    search_fields = ("hostname",)
    ordering = ("-last_seen",)


@admin.register(ProcessSnapshot)
class ProcessSnapshotAdmin(admin.ModelAdmin):
    list_display = ("host", "captured_at", "created_at")
    list_filter = ("host",)
    ordering = ("-captured_at",)


@admin.register(ProcessEntry)
class ProcessEntryAdmin(admin.ModelAdmin):
    list_display = ("snapshot", "pid", "ppid", "name", "cpu_percent", "memory_bytes")
    list_filter = ("snapshot", "name")
    search_fields = ("name", "cmdline")
    ordering = ("-cpu_percent",)
