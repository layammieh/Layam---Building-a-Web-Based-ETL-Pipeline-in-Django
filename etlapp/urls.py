from django.urls import path
from .views import upload_and_run

urlpatterns = [
    path('upload/', upload_and_run, name='etl_upload'),
]