from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser

from .serializers import PDFUploadSerializer
from .models import PDFReport

from api.pdf_parser_logic.services.pdf_service import PdfService

class PDFUploadView(APIView):
    """
    Endpoint para upload e processamento de arquivos PDF.
    Requer que o usuário esteja autenticado.
    """
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, *args, **kwargs):
        serializer = PDFUploadSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        pdf_file = serializer.validated_data['file']
        
        try:
            pdf_service = PdfService()
            file_bytes = pdf_file.read()
            json_result = pdf_service.extract_to_json(file_bytes)

            PDFReport.objects.create(
                uploaded_by=request.user,
                file_name=pdf_file.name,
                json_result=json_result
            )

            return Response({"resultado": json_result}, status=status.HTTP_200_OK)

        except RuntimeError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": "Ocorreu um erro interno no servidor."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)