# [NT 2026.010] DANFE RTC (IBS/CBS/IS) - testes do leiaute novo.
from pathlib import Path

from brazilfiscalreport.danfe import Danfe, DanfeConfig
from brazilfiscalreport.danfe.models import ProductInfo, ProductInfoRTC

FIXTURES = Path(__file__).parent / "fixtures" / "danfe"


def _danfe(xml_name, rtc=True):
    cfg = DanfeConfig()
    cfg.display_cbs_ibs = rtc
    cfg.display_is = rtc
    return Danfe(xml=(FIXTURES / xml_name).read_bytes(), config=cfg)


def test_produto_rtc_com_ibscbs_e_aliquota_efetiva():
    d = _danfe("nfe_reforma_tributaria.xml")
    p = d._get_products_info()[0]
    assert isinstance(p, ProductInfoRTC)
    assert "[NCM 08119000] [cClassTrib 000001]" in p.description
    assert p.cst_cfop.startswith("CST ") and "\nCFOP 5405" in p.cst_cfop
    assert p.bases.splitlines()[1] == "IBS/CBS 800,00"
    # gRed presente: imprime pAliqEfet (1,50) e nao pIBSUF (2)
    assert "IBS UF 1,50%" in p.rates
    assert "IBS UF 16,00" in p.values


def test_produto_rtc_sem_ibscbs_fica_vazio_sem_inferir():
    d = _danfe("nfe_test_sn.xml")
    p = d._get_products_info()[0]
    assert isinstance(p, ProductInfoRTC)
    lines = p.bases.splitlines()
    assert lines[1] == "IBS/CBS"  # sem valor: nao se preenche
    assert "CBS" in p.rates and "CBS 0" not in p.rates
    assert "cClassTrib" not in p.description


def test_sem_flag_mantem_leiaute_antigo():
    d = _danfe("nfe_reforma_tributaria.xml", rtc=False)
    assert isinstance(d._get_products_info()[0], ProductInfo)


def test_pdf_rtc_gera(tmp_path):
    for name in ("nfe_reforma_tributaria.xml", "nfe_test_sn.xml"):
        d = _danfe(name)
        out = tmp_path / f"{name}.pdf"
        d.output(str(out))
        assert out.stat().st_size > 1000
