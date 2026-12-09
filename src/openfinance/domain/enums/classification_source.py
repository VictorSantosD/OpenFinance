from enum import StrEnum


class ClassificationSource(StrEnum):
    REGRA = "regra"
    APRENDIZADO_DE_MAQUINA = "aprendizado_de_maquina"
    MANUAL = "manual"
    NAO_CLASSIFICADA = "nao_classificada"
