from django.urls import path
from .views import PDFUploadView

urlpatterns = [
    path('pdf/upload/', PDFUploadView.as_view(), name='pdf-upload'),
]
