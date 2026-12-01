from typing import NamedTuple


class ProductInfo(NamedTuple):
    code: str
    description: str
    ncm_sh: str
    cst: str
    cfop: str
    unid: str
    qty: str
    unit_price: str
    total_price: str
    bs_icms: str
    icms_value: str
    ipi_value: str
    icms_rate: str
    ipi_rate: str


class ProductInfoRTC(NamedTuple):
    """Linha do quadro de produtos no leiaute da NT 2026.010 (DANFE RTC)."""

    description: str
    cst_cfop: str
    qty_un: str
    unit_price: str
    total_price: str
    bases: str
    rates: str
    values: str


class BaseFieldInfo(NamedTuple):
    w: float
    description: str
    content: str
    type: str = ""
