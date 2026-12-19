"""kscan smoke testi (e02): baslangic + lokal komut + durum.

Calistirma:
    /home/gm/_python_venv/bin/python -m pytest \
        /home/gm/_krag-v3/tools/kscan/tests/test_smoke.py -q
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

KSCAN = Path(__file__).resolve().parent.parent / "kscan_cli.py"
PY = sys.executable


def _run(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
    return subprocess.run(
        [PY, str(KSCAN), *args], capture_output=True, text=True, timeout=timeout
    )


def test_help_calistirilir() -> None:
    """CLI girisi: 56 alt komut listelenir, traceback yok."""
    p = _run("--help")
    assert p.returncode == 0, f"--help exit={p.returncode}: {p.stderr[:300]}"
    for beklenen in ("search", "index", "bugs", "full-scan", "self-consistency"):
        assert beklenen in p.stdout, f"--help icinde '{beklenen}' komutu yok"
    assert "Traceback" not in p.stderr


def test_rules_list_lokal() -> None:
    """Lokal komut (index/LLM gerektirmeyen): built-in + kitaplik kurallari.

    E6: ./data/rules/ kitapligi otomatik yuklenir (5 built-in + starter pack).
    Sayi degisbilir (kural ekleme = veri dosyasi) — en az 5 built-in beklenir.
    """
    p = _run("rules", "--list")
    assert p.returncode == 0, f"rules --list exit={p.returncode}: {p.stderr[:300]}"
    assert "BUILTIN-NO-PRINT-DEBUG" in p.stdout
    import re

    m = re.search(r"Kurallar \((\d+)\)", p.stdout)
    assert m, f"kural sayisi ciktilari bulunamadi: {p.stdout[:200]}"
    assert int(m.group(1)) >= 5, f"en az 5 kural bekleniyor, bulunan: {m.group(1)}"


def test_llm_kapali() -> None:
    """LLM'siz mod: LLM_DISABLED=1 giris tarafinda ayarlanir."""
    p = _run("status")
    # status ya calisir ya da index yok hatasi verir; crash/traceback vermez
    birlesik = p.stdout + p.stderr
    assert "Traceback" not in birlesik, f"status crash: {birlesik[:300]}"


def test_json_sozdesmesi() -> None:
    """Hata yolu (e02): JSON cikti veya temiz hata metni; sessiz hata yok."""
    p = _run("rules", "--scan", "/gecmez-bir-yol.py")
    birlesik = (p.stdout + p.stderr).strip()
    assert birlesik, "hata yolu sessiz (cikti bos)"
    if p.returncode != 0:
        try:
            json.loads(p.stdout)
        except json.JSONDecodeError:
            assert "HATA" in birlesik.upper() or "hata" in birlesik.lower()


def test_brief_crash_yok() -> None:
    """A1 regresyon: advisor.quick_scan() gercek metot (once briefing() icinde
    return'dan sonra tanimli, erisilemez olu koddu -> AttributeError)."""
    p = _run("brief", "--json")
    birlesik = p.stdout + p.stderr
    assert "Traceback" not in birlesik, f"brief crash: {birlesik[:300]}"
    assert (
        "AttributeError" not in birlesik
    ), f"quick_scan attribute hatasi: {birlesik[:300]}"


def test_llmsiz_index_metadata_birikme() -> None:
    """Tuzak #8 + #9 regresyonu.

    #8: LLM'siz tam index'te metadata JSON doldurulmazsa BugScanner gibi
        metadata tuketicileri SESSIZ 0 sonuc verir.
    #9: Ayni instance'da art arda index() cagrisinda BM25/store metadata
        birikir -> duplicate chunk'lari diske yazar.
    """
    import os
    import tempfile

    fixture = Path(__file__).resolve().parent / "fixture_proj"
    assert fixture.exists(), "fixture_proj bulunamadi"

    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            sys.path.insert(0, str(KSCAN.parent / "kscan"))
            os.environ["LLM_DISABLED"] = "1"
            from indexer import CodeIndexer  # noqa: PLC0415

            idx = CodeIndexer()
            r1 = idx.index(str(fixture))
            assert r1["files"] > 0, f"dosya indexlenmedi: {r1}"

            meta = Path(tmp) / "data" / "code_metadata.json"
            assert meta.exists(), "metadata JSON yazilmadi (Tuzak #8)"
            entries = json.loads(meta.read_text(encoding="utf-8"))
            assert (
                len(entries) == r1["chunks"]
            ), f"metadata {len(entries)} entry != {r1['chunks']} chunk (Tuzak #8)"

            # Ayni instance'da ikinci tam index: birikme olmamali
            r2 = idx.index(str(fixture))
            entries2 = json.loads(meta.read_text(encoding="utf-8"))
            assert (
                len(entries2) == r2["chunks"]
            ), f"ikinci index'te birikme: {len(entries2)} entry != {r2['chunks']} chunk (Tuzak #9)"

        finally:
            os.chdir(KSCAN.parent)


def test_llmsiz_index_arama_zinciri() -> None:
    """Deger zinciri (LLM'siz): index -> BM25 kalici dosya -> arama sonuc.

    Arama, kscan'in LLM'siz moddaki ana degeridir; bu zincir koparsa
    search/bugs/ask gibi komutlar sessiz bosluk verir.
    """
    import os
    import tempfile

    fixture = Path(__file__).resolve().parent / "fixture_proj"
    assert fixture.exists(), "fixture_proj bulunamadi"

    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            sys.path.insert(0, str(KSCAN.parent / "kscan"))
            os.environ["LLM_DISABLED"] = "1"
            from indexer import CodeIndexer  # noqa: PLC0415

            idx = CodeIndexer()
            r = idx.index(str(fixture))
            assert r["chunks"] > 0, f"chunk uretilmedi: {r}"

            bm25_path = Path(tmp) / "data" / "code_index_bm25.json"
            assert bm25_path.exists(), "BM25 kalici dosya yazilmadi"

            from bm25_index import BM25Index  # noqa: PLC0415

            bm = BM25Index.load(str(bm25_path))
            sonuc = bm.search("hello merhaba", top_k=3)
            assert sonuc, "BM25 arama sonuc donmedi (deger zinciri koptu)"
        finally:
            os.chdir(KSCAN.parent)


def test_llm_policy() -> None:
    """C1 regresyon: KSCAN_LLM=1 LLM katmanini acar; varsayilan kapali."""
    import os

    sys.path.insert(0, str(KSCAN.parent))
    import kscan_cli as kscan_mod  # noqa: PLC0415

    try:
        os.environ.pop("KSCAN_LLM", None)
        os.environ.pop("LLM_DISABLED", None)
        assert kscan_mod.apply_llm_policy() == "off"
        assert os.environ.get("LLM_DISABLED") == "1", "varsayilan kapali degil"

        os.environ["KSCAN_LLM"] = "1"
        assert kscan_mod.apply_llm_policy() == "on"
        assert "LLM_DISABLED" not in os.environ, "KSCAN_LLM=1 iken LLM_DISABLED kaldi"
    finally:
        os.environ.pop("KSCAN_LLM", None)
        os.environ["LLM_DISABLED"] = "1"


def test_fullscan_skip_flag() -> None:
    """A5 regresyon: AnalyzerContext(skip=[...]) listedeki analizoru calistirmaz.

    CLI'yi quick-scan/full-scan --skip uzerinden besler; burada kural
    katmaninda dogrulanir (normalize edilmis skor 0-1 araliginda kalir).
    """
    import os
    import tempfile

    fixture = Path(__file__).resolve().parent / "fixture_proj"
    assert fixture.exists(), "fixture_proj bulunamadi"

    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            sys.path.insert(0, str(KSCAN.parent / "kscan"))
            os.environ["LLM_DISABLED"] = "1"
            from analyzer_context import AnalyzerContext  # noqa: PLC0415
            from indexer import CodeIndexer  # noqa: PLC0415

            idx = CodeIndexer()
            r = idx.index(str(fixture))
            assert r["chunks"] > 0, f"chunk uretilmedi: {r}"

            meta = Path(tmp) / "data" / "code_metadata.json"
            ctx = AnalyzerContext(
                meta_path=str(meta), skip=["bug_scanner", "bilinmeyen_ad"]
            )
            assert ctx.load(), "metadata yuklenemedi"

            sonuc = ctx.analyze("hello")
            assert "error" not in sonuc, f"analyze hatasi: {sonuc}"
            assert (
                "bug_scanner" not in sonuc["analyzers"]
            ), "skip'li analiz bug_scanner calistirdi"
            assert "bilinmeyen_ad" not in sonuc["analyzers"]
            assert (
                0.0 <= sonuc["combined_risk"] <= 1.0
            ), f"normalize sonrasi skor aralig disi: {sonuc['combined_risk']}"
        finally:
            os.chdir(KSCAN.parent)
