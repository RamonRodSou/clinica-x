from ..models.pdf_model import PdfModel

class PdfService:
    def extract_to_json(self, file_bytes: bytes) -> dict:
        """
        Processa os bytes de um arquivo PDF em memória, extrai seu conteúdo
        de forma estruturada e o retorna como um dicionário.

        Args:
            file_bytes: O conteúdo do arquivo PDF em bytes.

        Returns:
            Um dicionário com os dados extraídos.
            
        Raises:
            RuntimeError: Se houver um problema ao processar o PDF.
        """
        try:
            report_model = PdfModel(pdf_bytes=file_bytes)
            
            json_data = report_model.parse()
            
            return json_data
        except Exception as e:
            print(f"Erro ao processar o PDF no serviço: {e}")
            raise RuntimeError("Falha ao analisar o arquivo PDF.") from e