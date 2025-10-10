import re
from enuns.Vitaminas import Vitaminas
from enuns.Minerais import Minerais
from enuns.OligoElementos import OligoElementos
from enuns.Ratios import Ratios
from enuns.MetaisPesados import MetaisPesados
from enuns.IndicadoresDetox import IndicadoresDetox
from enuns.IndicadoresDigestao import IndicadoresDigestao
from enuns.IndicadoresStatusEquilibrio import IndicadoresStatusEquilibrio
from enuns.IndicadoresStatusEstresse import IndicadoresStatusEstresse
from enuns.IndicadoresStatusMental import IndicadoresStatusMental
from enuns.IndicadoresPercentualMassa import IndicadoresPercentualMassa
from enuns.IndicadoresPercentualPele import IndicadoresPercentualPele
from enuns.IndicadoresPercentualCabelos import IndicadoresPercentualCabelos
from enuns.IndicadoresPercentualArticulacoes import IndicadoresPercentualArticulacoes

PERSONAL_DATA_PATTERNS = {
    "nome": r"RELATÓRIO DE\s+(.*?)\n",
    "idade": r"(\d+)\s+anos",
    "dataNascimento": r"Nascido\(a\) em\s+([\d/]+)",
    "sexo": r"(Masculino|Feminino)",
    "pesoKg": r"(\d+)\s*Kg",
    "altura": r"(\d+m\s*\d+)",
    "tipoSanguineo": r"Tipo sanguíneo\s+([A-Z]+)",
    "dataRelatorio": r"Data:\s+([\d/]+\s+[\d:]+)",
    "email": r"([\w\.-]+@[\w\.-]+)",
    "telefone": r"(\d{8})",
    "endereco": r"((?:Av\.|Rua)[\s\S]*?(?:- [A-Z]{2}|[A-Za-z]+ de janeiro))"
}

STRUCTURE_MAP = {
    "analises": {
        "vitaminas": Vitaminas, "minerais": Minerais, "oligoElementos": OligoElementos,
        "ratios": Ratios, "metaisPesados": MetaisPesados,
    },
    "indicadoresGerais": {
        "equilibrioGeral": IndicadoresStatusEquilibrio, "digestao": IndicadoresDigestao,
        "detox": IndicadoresDetox, "estresseOxidativo": IndicadoresStatusEstresse,
        "condicaoMental": IndicadoresStatusMental, "massaCorporal": IndicadoresPercentualMassa,
        "antiEnvelhecimentoPele": IndicadoresPercentualPele, "cabelosUnhas": IndicadoresPercentualCabelos,
        "articulacoes": IndicadoresPercentualArticulacoes,
    }
}

SCALE_VALUES = {-100, -75, -50, -25, 0, 25, 33, 50, 66, 75, 100}

EXTRACTION_SECTIONS = {
    "vitaminas": [item.value for item in Vitaminas],
    "minerais": [item.value for item in Minerais],
    "oligoElementos": [item.value for item in OligoElementos],
    "metaisPesados": [item.value for item in MetaisPesados],
}

RATIOS_SECTION = [item.value for item in Ratios]

OXIDATIVE_STRESS_SECTION = [item.value for item in IndicadoresStatusEstresse]

INDICATORS_SECTIONS = {
    "equilibrioGeral": [item.value for item in IndicadoresStatusEquilibrio],
    "digestao": [item.value for item in IndicadoresDigestao],
    "detox": [item.value for item in IndicadoresDetox],
    "condicaoMental": [item.value for item in IndicadoresStatusMental],
    "massaCorporal": [item.value for item in IndicadoresPercentualMassa],
    "antiEnvelhecimentoPele": [item.value for item in IndicadoresPercentualPele],
    "cabelosUnhas": [item.value for item in IndicadoresPercentualCabelos],
    "articulacoes": [item.value for item in IndicadoresPercentualArticulacoes],
}