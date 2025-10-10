import re
from typing import Dict, Any
from config.mappings import STRUCTURE_MAP

def apply_business_rules(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Aplica as regras de negócio para definir o status de cada item
    com base em seu valor percentual.
    """

    if "vitaminas" in data.get("analises", {}):
        for item in data["analises"]["vitaminas"]:
            if isinstance(valor := item.get('valor'), (int, float)):
                if 0 <= valor <= 33: item['status'] = "A corrigir"
                elif 34 <= valor <= 66: item['status'] = "Atenção"
                elif 67 <= valor <= 100: item['status'] = "Zona Ideal"

    for section_key in ["minerais", "oligoElementos"]:
        if section_key in data.get("analises", {}):
            for item in data["analises"][section_key]:
                if isinstance(valor := item.get('valor'), (int, float)):
                    if -100 <= valor <= -51: item['status'] = "A corrigir"
                    elif -50 <= valor <= -25: item['status'] = "Menos que a zona ideal"
                    elif -24 <= valor <= 25: item['status'] = "Zona Ideal"
                    elif 26 <= valor <= 50: item['status'] = "Além da zona ideal"
                    elif 51 <= valor <= 100: item['status'] = "A corrigir"

    if "metaisPesados" in data.get("analises", {}):
        for item in data["analises"]["metaisPesados"]:
            if isinstance(valor := item.get('valor'), (int, float)):
                if 0 <= valor <= 33: item['status'] = "Zona Ideal"
                elif 34 <= valor <= 66: item['status'] = "Atenção"
                elif 67 <= valor <= 100: item['status'] = "A corrigir"
    
    sections_to_process = [
        "equilibrioGeral", "digestao", "detox", "estresseOxidativo",
        "condicaoMental", "antiEnvelhecimentoPele", "cabelosUnhas", "articulacoes"
    ]

    if "indicadoresGerais" in data:
        for section_key in sections_to_process:
            if section_key in data["indicadoresGerais"]:
                for item in data["indicadoresGerais"][section_key]:
                    if isinstance(valor := item.get('valor'), (int, float)):
                        if valor < 33: item['status'] = "Ruim"
                        elif 33 <= valor <= 66: item['status'] = "A corrigir"
                        else: item['status'] = "Bom"
    
    if "massaCorporal" in data.get("indicadoresGerais", {}):
        for item in data["indicadoresGerais"]["massaCorporal"]:
            if item.get("nome") == "Excesso de Massa Gorda" and isinstance(valor := item.get("valor"), int):
                if 0 <= valor <= 33: item["status"] = "Tendência Aquosa"
                elif 34 <= valor <= 66: item["status"] = "Tendência Fibrosa"
                elif 67 <= valor <= 100: item["status"] = "Tendência Adiposa"

    return data

def ensure_complete_structure(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Garante que todos os itens esperados dos Enums existam na saída,
    preenchendo os ausentes com um status padrão.
    """
    for category, sections in STRUCTURE_MAP.items():
        if category not in data: continue
        for section_key, enum_class in sections.items():
            if section_key not in data[category]: continue
            
            extracted_items = data[category][section_key]
            found_names = {item['nome'] for item in extracted_items}

            for enum_item in enum_class:
                expected_name = re.sub(r'[\\/()]', '', enum_item.value).replace('  ', ' ').strip()
                if expected_name not in found_names:
                    extracted_items.append({
                        "nome": expected_name,
                        "valor": None,
                        "status": "Não encontrado"
                    })
    return data