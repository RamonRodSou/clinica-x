import re
import fitz
from typing import List, Dict, Any, Optional
from config.mappings import PERSONAL_DATA_PATTERNS, SCALE_VALUES

def _find_main_value(percentages: List[int], words_on_line: List, page_width: float) -> Optional[int]:
    """Isola o valor percentual principal da linha, ignorando valores de escala."""
    unique_values = [p for p in percentages if p not in SCALE_VALUES]
    
    if len(unique_values) == 1:
        return unique_values[0]
    
    if len(unique_values) > 1:
        page_center_x = page_width / 2
        closest_val = None
        min_dist = float('inf')
        for p_val in unique_values:
            for w_info in words_on_line:
                if f"{p_val}%" in w_info[4]:
                    word_center_x = (w_info[0] + w_info[2]) / 2
                    dist = abs(page_center_x - word_center_x)
                    if dist < min_dist:
                        min_dist = dist
                        closest_val = p_val
        return closest_val
        
    return percentages[-1] if percentages else None

def extract_personal_data(raw_text: str) -> Dict[str, Any]:
    """Extrai os dados pessoais do texto bruto usando regex."""
    result = {}
    for field, pattern in PERSONAL_DATA_PATTERNS.items():
        match = re.search(pattern, raw_text, re.IGNORECASE | re.DOTALL)
        if match:
            value = match.group(1).strip()
            value = re.sub(r'\(cid:\d+\)', '', value)
            value = re.sub(r'\s+', ' ', value)
            result[field] = value
    return result

def extract_comments(raw_text: str) -> Optional[str]:
    """Extrai a seção de comentários do texto."""
    match = re.search(r"Comentários:\s*(.*)", raw_text, re.DOTALL)
    return match.group(1).strip() if match else None

def extract_linear_data(pages: List[fitz.Page], item_names: List[str]) -> List[Dict[str, Any]]:
    """
    Extrai dados de itens dispostos em linhas, como vitaminas e minerais.
    Usa análise espacial para associar o nome do item ao seu valor e status na mesma linha.
    """
    results = []
    found_items = set()

    for page in pages:
        all_words_on_page = page.get_text("words")
        
        for item_name in item_names:
            clean_name = re.sub(r'[\\/()]', '', item_name).replace('  ', ' ').strip()
            if clean_name in found_items:
                continue

            item_rects = page.search_for(item_name.strip())
            if not item_rects:
                continue
            
            item_rect = item_rects[0]
            words_on_line = [
                w for w in all_words_on_page
                if max(item_rect.y0, w[1]) < min(item_rect.y1, w[3])
            ]
            
            percentages_on_line = []
            status = None
            for word_info in words_on_line:
                word_text = word_info[4]
                if "%" in word_text:
                    if match := re.search(r"(-?\d+)%", word_text):
                        percentages_on_line.append(int(match.group(1)))
                elif word_text.lower().replace(" ", "") in ("bom", "ruim", "acorrigir"):
                    status = word_text

            if not percentages_on_line:
                continue
                
            value = _find_main_value(percentages_on_line, words_on_line, page.rect.width)

            if value is not None:
                results.append({"nome": clean_name, "valor": value, "status": status})
                found_items.add(clean_name)
    return results

def extract_ratio_data(pages: List[fitz.Page], item_names: List[str]) -> List[Dict[str, Any]]:
    """Extrai dados dos gráficos de ratio, que possuem uma estrutura espacial diferente."""
    results = []
    found_items = set()

    for page in pages:
        for item_name in item_names:
            clean_name = re.sub(r'[\\/]', '', item_name).strip()
            if clean_name in found_items:
                continue

            item_rects = page.search_for(item_name.strip())
            if not item_rects:
                continue
            
            item_rect = item_rects[0]
            search_box = item_rect.irect + (-80, -80, 80, 80)
            words_in_box = page.get_text("words", clip=search_box)

            percentages = []
            status_word = None
            for w_info in words_in_box:
                word_text = w_info[4]
                if "%" in word_text:
                    if match := re.search(r"(-?\d+)", word_text):
                        percentages.append({'value': int(match.group(1))})
                elif word_text.lower() in ("bom", "ruim", "a corrigir"):
                    status_word = word_text
            
            non_scale_percentages = [p['value'] for p in percentages if p['value'] not in [-100, 100]]
            
            value = None
            if len(non_scale_percentages) == 1:
                value = non_scale_percentages[0]
            elif not non_scale_percentages and percentages:
                value = percentages[0]['value']

            if value is not None:
                results.append({"nome": clean_name, "valor": value, "status": status_word})
                found_items.add(clean_name)
    return results

def extract_oxidative_stress_data(pages: List[fitz.Page], item_names: List[str]) -> List[Dict[str, Any]]:
    """
    Extrai dados da seção de estresse oxidativo usando uma regra simples:
    identifica a linha de dados correta verificando a presença de um valor percentual (%).
    """
    results = []
    found_items = set()

    for page in pages:
        all_words_on_page = page.get_text("words")

        for item_name in item_names:
            clean_name = re.sub(r'[\\/()]', '', item_name).replace('  ', ' ').strip()
            if clean_name in found_items:
                continue

            possible_rects = page.search_for(item_name.strip())
            if not possible_rects:
                continue

            item_rect = None
            
            for rect in possible_rects:
                has_percentage_on_line = any(
                    "%" in word_info[4] for word_info in all_words_on_page
                    if max(rect.y0, word_info[1]) < min(rect.y1, word_info[3])
                )

                if has_percentage_on_line:
                    item_rect = rect
                    break  

            if item_rect is None:
                continue
            
            words_on_line = [
                w for w in all_words_on_page
                if max(item_rect.y0, w[1]) < min(item_rect.y1, w[3])
            ]
            
            percentages_on_line = []
            status = None
            for word_info in words_on_line:
                word_text = word_info[4]
                if "%" in word_text:
                    if match := re.search(r"(-?\d+)%", word_text):
                        percentages_on_line.append(int(match.group(1)))
                elif word_text.lower().replace(" ", "") in ("bom", "ruim", "acorrigir"):
                    status = word_text

            if not percentages_on_line:
                continue
                
            value = _find_main_value(percentages_on_line, words_on_line, page.rect.width)

            if value is not None:
                results.append({"nome": clean_name, "valor": value, "status": status})
                found_items.add(clean_name)
    return results