from typing import Dict, Any, Optional

from ..utils.pdf_handler import PdfHandler
from ..processing import extractors, rules
from config.mappings import EXTRACTION_SECTIONS, RATIOS_SECTION, INDICATORS_SECTIONS, OXIDATIVE_STRESS_SECTION

class PdfModel:
    """
    Facade para o processo de extração e análise de relatórios de saúde em PDF.
    """
    def __init__(self, pdf_path: Optional[str] = None, pdf_bytes: Optional[bytes] = None):
        """
        Inicializa o modelo com o caminho ou os bytes do arquivo PDF.
        """

        self._pdf_handler = PdfHandler(pdf_path=pdf_path, pdf_bytes=pdf_bytes)

    def parse(self) -> Dict[str, Any]:
        """
        Executa o pipeline completo de processamento do PDF.
        """
        with self._pdf_handler as handler:

            raw_text = handler.raw_text
            pages = handler.pages
            
            parsed_data = {
                "dadosPessoais": extractors.extract_personal_data(raw_text),
                "analises": self._extract_analises(pages),
                "indicadoresGerais": self._extract_indicadores(pages),
                "comentarios": extractors.extract_comments(raw_text)
            }
            
            complete_data = rules.ensure_complete_structure(parsed_data)
            processed_data = rules.apply_business_rules(complete_data)
            
            return processed_data

    def _extract_analises(self, pages) -> Dict[str, Any]:
        """Orquestra a extração da seção 'analises'."""
        data = {}
        for section, items in EXTRACTION_SECTIONS.items():
            data[section] = extractors.extract_linear_data(pages, items)
        
        data["ratios"] = extractors.extract_ratio_data(pages, RATIOS_SECTION)
        return data

    def _extract_indicadores(self, pages) -> Dict[str, Any]:
        """Orquestra a extração da seção 'indicadoresGerais'."""
        data = {}
        for section, items in INDICATORS_SECTIONS.items():
            data[section] = extractors.extract_linear_data(pages, items)
        return data
    

    def _extract_indicadores(self, pages) -> Dict[str, Any]:
        """Orquestra a extração da seção 'indicadoresGerais'."""
        data = {}

        for section, items in INDICATORS_SECTIONS.items():
            data[section] = extractors.extract_linear_data(pages, items)
        
        data["estresseOxidativo"] = extractors.extract_oxidative_stress_data(
            pages, OXIDATIVE_STRESS_SECTION
        )
        
        return data