from rest_framework import serializers

class PDFUploadSerializer(serializers.Serializer):
    """Valida o arquivo enviado no upload."""
    file = serializers.FileField(max_length=100)