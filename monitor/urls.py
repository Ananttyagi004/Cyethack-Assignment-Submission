from django.urls import path
from . import views

urlpatterns = [
    path('processes/upload/', views.ProcessUploadAPIView.as_view(), name='process-upload'),
    path('hosts/', views.HostsListAPIView.as_view(), name='hosts-list'),
    path('hosts/<str:hostname>/snapshot/latest/', views.LatestSnapshotAPIView.as_view(), name='latest-snapshot'),
     path('hosts/<str:hostname>/snapshot/latest/html/', views.latest_snapshot_html, name='latest-snapshot-html'),
]
