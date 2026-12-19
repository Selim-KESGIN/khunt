"""Gerçek tam tarama (full-scan B): 26 analizorun tamamı tek komutta.

Fazlar:
    Faz 1 — Proje seviyesi (hedef gerektirmez):
        bug_scanner, owasp_scanner (bugs çıktısını tüketir), standards_checker,
        patterns, clone_detector, legal_analyzer, feature_analyzer, depgraph,
        xref, architect, insights, git_intel (git deposu varsa)
    Faz 2 — Cross-risk (5 analizör; en riskli top-N fonksiyon):
        bug_scanner, reviewer, predictor, git_intel, test_coverage(testgen)
    Faz 3 — Hedef bazlı (hedefler Faz 2 top-N'den OTOMATİK alınır):
        dataflow (dosya), cfg_analyzer (dosya), impact (fonksiyon),
        rule_chain (fonksiyon), trend (fonksiyon), smart_risk (fonksiyon)
    Faz 4 — LLM katmanı (yalnızca KSCAN_LLM=1): ai_interpreter

Parametre uyumu (farklı girdi sozlesmeleri nasil birlestirilir):
    - Hedefsiz (proje seviyesi) analizorler: dogrudan calistirilir.
    - owasp_scanner: bug_scanner cikti pipeline icinde verilir.
    - Hedef bazli analizorler: hedef, Faz 2'nin en riskli top-N fonksiyonundan
      otomatik secilir; kullanici hedef yazmaz.
    - git_intel: hedef proje git deposu ise calisir; degilse rapor "calistirilamadi"
      + neden olarak doner (sessiz 0 degil).
    - LLM analizorleri (ai_interpreter, self_consistency): KSCAN_LLM=1 ise calisir.
    - self_perfect: dosya YAZAR; tarama sirasinda otomatik calistirilMAZ,
      raporda "manuel komutla calistirilir" notu verilir.
    - resource_analyzer: runtime snapshot gerektirir; snapshot yoksa not verilir.
    - custom_rule_engine: ozel kural dosyasi gerektirir; yoksa not verilir.
    - domain_plugin: analizor degil, analizorler icin framework; rapor'da not.

Kullanim:
    suite = FullScanSuite("/abs/proje", top_n=10)
    rapor = suite.run()
"""

from __future__ import annotations

import json
import logging
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

META_PATH = "./data/code_metadata.json"
CACHE_PATH = "./data/scan_cache.json"

# 26 resmi analizor (README v9.1.0 §4) — rapor envanteri bu listeye gore doner.
ANALYZER_26 = [
    "bug_scanner",
    "reviewer",
    "predictor",
    "smart_risk",
    "patterns",
    "dataflow",
    "cfg_analyzer",
    "owasp_scanner",
    "clone_detector",
    "impact",
    "depgraph",
    "xref",
    "insights",
    "git_intel",
    "architect",
    "domain_plugin",
    "legal_analyzer",
    "standards_checker",
    "resource_analyzer",
    "ai_interpreter",
    "feature_analyzer",
    "custom_rule_engine",
    "rule_chain",
    "self_consistency",
    "self_perfect",
    "testgen",
]


def _ok(sonuc: Any, not_: str = "") -> Dict[str, Any]:
    """Basarili analizor sonucu."""
    return {"durum": "calisti", "not": not_, "sonuc": sonuc}


def _fail(not_: str) -> Dict[str, Any]:
    """Calistirilamayan analizor (neden raporlanir; sessiz 0 degil)."""
    return {"durum": "calistirilamadi", "not": not_, "sonuc": None}


def _skip(not_: str = "kullanici tarafindan atlandi") -> Dict[str, Any]:
    return {"durum": "atlandi", "not": not_, "sonuc": None}


def _note(not_: str) -> Dict[str, Any]:
    """Tarama kapsamindan bilerek disinda olanlar (nedeniyle)."""
    return {"durum": "not", "not": not_, "sonuc": None}


def _worker_suite_step(suite: "FullScanSuite", metot_adi: str) -> Dict[str, Any]:
    """Calisan surec gorevi: suite'un tek bir analizor metodunu kosur.

    Suite kucuk ve picklable'dir (str/int/set/bool + bos dict'ler); metadata
    calisan surec icinde ilgili analizor tarafindan diskten okunur. Module
    seviyesinde tanimli olmasi ProcessPoolExecutor ile transfer icindir.
    """
    fn = getattr(suite, metot_adi)
    try:
        return fn()
    except Exception as e:
        return _fail(f"{type(e).__name__}: {e}")


class FullScanSuite:
    """26 analizorlu gerçek tam tarama orkestratörü."""

    def __init__(
        self,
        project_path: str,
        top_n: int = 10,
        skip: Optional[List[str]] = None,
        llm: bool = False,
        use_cache: bool = True,
        meta_path: Optional[str] = None,
    ) -> None:
        self.project_path = str(Path(project_path).resolve())
        self.meta_path = meta_path or META_PATH  # diff modu: filtreli metadata
        self.top_n = top_n
        self.skip = set(skip or [])
        self.llm = llm
        self.use_cache = use_cache
        self._results: Dict[str, Dict[str, Any]] = {}
        self._phase_timings: Dict[str, float] = {}
        self._bugs: List[Dict[str, Any]] = []
        self._top_functions: List[Dict[str, Any]] = []
        self._cache_status = "disabled" if not use_cache else "miss"

    # ------------------------------------------------------------------
    # Public
    # ------------------------------------------------------------------

    def run(self) -> Dict[str, Any]:
        """Tam taramayi calistirir, entegre rapor dondurur."""
        t0 = time.time()

        # Faz 0: index (C5: *.py) + metadata kontrolu
        from indexer import CodeIndexer

        idx = CodeIndexer()
        index_result = idx.index(self.project_path, glob_pattern="*.py")
        if "error" in index_result:
            return {
                "hata": index_result["error"],
                "suresi_sn": round(time.time() - t0, 1),
            }

        if not Path(self.meta_path).exists():
            return {
                "hata": f"Metadata yazilmadi: {self.meta_path}",
                "suresi_sn": round(time.time() - t0, 1),
            }

        # Cache: metadata icerik hash'i ile anahtarla (kod degisirse otomatik gecerli kisilir)
        cache_key = self._cache_key()
        if self.use_cache and cache_key:
            saved = self._load_cache().get(cache_key)
            if isinstance(saved, dict) and saved.get("analizorler"):
                self._results = saved["analizorler"]
                self._top_functions = (self._results.get("cross_risk_5") or {}).get(
                    "sonuc", {}
                ).get("fonksiyonlar", []) or []
                self._cache_status = "hit"

        if self._cache_status != "hit":
            # Faz 1: proje seviyesi
            self._t("faz1", self._run_phase1)
            # Faz 2: cross-risk (5 analizor)
            self._t("faz2", self._run_phase2)
            # Faz 3: hedef bazli (hedefler = Faz 2 top-N)
            self._t("faz3", self._run_phase3)
            if self.use_cache and cache_key:
                self._save_cache(cache_key)

        # Faz 4: LLM katmani (her zaman taze; LLM kapaliysa not olarak)
        self._t("faz4", self._run_phase4)

        sure = round(time.time() - t0, 1)
        return {
            "proje": self.project_path,
            "index": {
                "dosya": index_result.get("files"),
                "chunk": index_result.get("chunks"),
                "sure_sn": index_result.get("time_seconds"),
            },
            "cache": self._cache_status,
            "faza": self._phase_timings,
            "analizorler": self._results,
            "envanter": self._envanter(),
            "suresi_sn": sure,
        }

    # ------------------------------------------------------------------
    # Faz 1 — Proje seviyesi
    # ------------------------------------------------------------------

    def _run_phase1(self) -> None:
        # 10 bagimsiz analizor: cekirdek basina 1 gorev, bosalan cekirdege dinamik atama
        self._run_steps_parallel(
            [
                ("bug_scanner", "_f1_bug_scanner"),
                ("standards_checker", "_f1_standards"),
                ("patterns", "_f1_patterns"),
                ("clone_detector", "_f1_clones"),
                ("legal_analyzer", "_f1_legal"),
                ("feature_analyzer", "_f1_feature"),
                ("depgraph", "_f1_depgraph"),
                ("architect", "_f1_architect"),
                ("insights", "_f1_insights"),
                ("git_intel", "_f1_git_intel"),
                ("custom_rules", "_f1_custom_rules"),
            ]
        )
        # owasp, bug_scanner ciktisini tuketir → paralel grup sonrasinda ana surecte
        if "owasp_scanner" in self.skip:
            self._results["owasp_scanner"] = _skip()
        else:
            bug_res = self._results.get("bug_scanner")
            if not isinstance(bug_res, dict) or bug_res.get("durum") != "calisti":
                self._results["owasp_scanner"] = _fail(
                    "bug_scanner calistirilamadi (owasp ona bagimli)"
                )
            else:
                self._bugs = (bug_res.get("sonuc") or {}).get("bugs", []) or []
                self._step("owasp_scanner", self._f1_owasp)
        self._results["domain_plugin"] = _note(
            "analizor degil, analizorler icin framework (DomainPlugin); her analizor bu uzerinden domain baglar"
        )
        self._results["resource_analyzer"] = _note(
            "runtime snapshot gerektirir (calisma aninda bellek/cpu); tarama modunda calistirilamaz — `resource --snapshot` komutuyla"
        )
        # Not: gercek kural taramasi "custom_rules" analizorunde (Faz-1 paralel, E6);
        # bu anahtar motorun kendisini tanimlar (framework notu).
        self._results["custom_rule_engine"] = _note(
            "motor tanimi (CustomRuleEngine); aktif tarama = 'custom_rules' analizoru "
            "(built-in + ./data/rules/ kitapligi; kural ekleme = YAML dosyasi)"
        )
        self._results["self_perfect"] = _note(
            "dosya YAZAR (self-healing); tarama modunda otomatik calistirilmaz — `self-perfect` komutuyla"
        )

    def _f1_bug_scanner(self) -> Dict[str, Any]:
        from bug_scanner import BugScanner

        bs = BugScanner()
        if not bs.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        bugs = bs.scan()
        self._bugs = bugs
        ozet = bs.summary()
        return _ok(
            {
                "toplam": len(bugs),
                "ozet": ozet,
                "bugs": bugs,  # pipeline: owasp ana surecte bu listeyi tuketir
                "ornekler": bugs[:20],
            },
            f"{len(bugs)} bulgu",
        )

    def _f1_owasp(self) -> Dict[str, Any]:
        if not self._bugs:
            # Bulgu yok = temiz sonuc, hata degil (pipeline dogru calisti).
            return _ok(
                {"ozet": {"total": 0}, "ornekler": []},
                "0 bulgu — siniflandirilacak sey yok",
            )
        from owasp_scanner import OWASPScanner

        os_ = OWASPScanner()
        zengin = os_.scan(self._bugs)
        ozet = os_.summary(self._bugs)
        return _ok(
            {"ozet": ozet, "ornekler": zengin[:20]},
            f"{ozet.get('total', len(zengin))} bulgu siniflandirildi",
        )

    def _f1_standards(self) -> Dict[str, Any]:
        from standards_checker import StandardsChecker

        sc = StandardsChecker(Path(self.project_path))
        ihlaller = sc.check_all()
        ozet = sc.summary()
        return _ok(
            {
                "ozet": {k: v for k, v in ozet.items() if k != "top_violations"},
                "ornekler": [
                    {
                        "rule": v.rule_id,
                        "file": v.file,
                        "line": v.line,
                        "msg": v.message,
                    }
                    for v in ozet.get("top_violations", [])
                ],
            },
            f"{ozet.get('total_violations', len(ihlaller))} ihlal, skor {ozet.get('score')}/100 ({ozet.get('grade')})",
        )

    def _f1_patterns(self) -> Dict[str, Any]:
        from patterns import PatternDetector

        pd = PatternDetector()
        if not pd.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        desenler = pd.detect()
        return _ok(
            {"toplam": len(desenler), "ornekler": desenler[:20]},
            f"{len(desenler)} desen/anti-desen",
        )

    def _f1_clones(self) -> Dict[str, Any]:
        from clone_detector import CloneDetector

        cd = CloneDetector()
        if not cd.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        t1 = cd.detect_type1()
        t2 = cd.detect_type2()
        return _ok(
            {"type1": len(t1), "type2": len(t2), "type1_ornek": t1[:5]},
            f"type1={len(t1)}, type2={len(t2)}",
        )

    def _f1_legal(self) -> Dict[str, Any]:
        import json as _json

        from legal_analyzer import LegalAnalyzer

        meta = Path(self.meta_path)
        if not meta.exists():
            return _fail("metadata yok")
        chunks = _json.loads(meta.read_text(encoding="utf-8"))
        metin = "\n\n".join(ch.get("text", "") for ch in chunks)
        la = LegalAnalyzer()
        bulgular = la.analyze(metin, file_path=self.project_path)
        return _ok(
            {"toplam": len(bulgular), "ornekler": bulgular[:20]},
            f"{len(bulgular)} hukuki bulgu",
        )

    def _f1_custom_rules(self) -> Dict[str, Any]:
        # E6: YAML kural kitapligi — kurallar kod degil veri.
        # Kaynaklar: built-in (5) + ./data/rules/*.yaml|json (kitaplik).
        # Bulgular "bugs" anahtari altinda: SARIF/baseline/strictness otomatik alir.
        from custom_rule_engine import CustomRuleEngine

        engine = CustomRuleEngine()
        engine.load_builtin()
        kitaplik = Path("./data/rules")
        if kitaplik.is_dir():
            engine.load_dir(str(kitaplik))
        if not engine._rules:
            return _fail("kural yok (built-in + kitaplik)")

        dosyalar = sorted(Path(self.project_path).rglob("*.py"))
        bulgular: List[Dict[str, Any]] = []
        for dosya in dosyalar:
            try:
                metin = dosya.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            bulgular.extend(engine.scan(metin, file_path=str(dosya)))

        by_sev: Dict[str, int] = {}
        for b in bulgular:
            by_sev[str(b.get("severity", "?"))] = (
                by_sev.get(str(b.get("severity", "?")), 0) + 1
            )
        ozet = {
            "toplam": len(bulgular),
            "by_severity": by_sev,
            "kural_sayisi": len(engine._rules),
        }
        return _ok(
            {
                "toplam": len(bulgular),
                "ozet": ozet,
                "bugs": bulgular,
                "ornekler": bulgular[:20],
            },
            f"{len(bulgular)} bulgu ({len(engine._rules)} kural)",
        )

    def _f1_feature(self) -> Dict[str, Any]:
        from feature_analyzer import FeatureAnalyzer

        fa = FeatureAnalyzer()
        if not fa.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        features = fa.detect_features()
        return _ok(
            {
                "feature_sayisi": len(features),
                "features": {k: len(v) for k, v in features.items()},
            },
            f"{len(features)} feature",
        )

    def _f1_depgraph(self) -> Dict[str, Any]:
        from depgraph import DepGraph

        dg = DepGraph()
        if not dg.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        en_cok_import = dg.most_imported(top_n=10)
        en_cok_cagri = dg.most_called(top_n=10)
        return _ok(
            {"en_cok_import": en_cok_import, "en_cok_cagri": en_cok_cagri},
            "top10 import/cagri haritalandi",
        )

    def _f3_xref(self) -> Dict[str, Any]:
        from xref import CrossReference

        xr = CrossReference()
        if not xr.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        # Hedef bazli: en riskli top fonksiyonlarin cagiran haritasi (Faz 2 bitti)
        hedefler = [t["function"] for t in self._top_functions[:5]]
        cagiranlar: Dict[str, Any] = {}
        for fn in hedefler:
            try:
                cagiranlar[fn] = xr.who_calls(fn)
            except Exception as e:
                cagiranlar[fn] = {"hata": str(e)}
        return _ok(
            {"top_fonksiyon_cagiran": cagiranlar},
            f"{len(cagiranlar)} fonksiyonun cagiran haritasi",
        )

    def _f1_architect(self) -> Dict[str, Any]:
        from architect import ArchitectureAnalyzer

        arch = ArchitectureAnalyzer()
        if not arch.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        return _ok(
            {
                "katmanlar": arch.layer_summary(),
                "mimari": arch.detect_architecture(),
            },
            "katman + mimari tespiti",
        )

    def _f1_insights(self) -> Dict[str, Any]:
        from insights import Insights

        ins = Insights()
        if not ins.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        return _ok(
            {
                "ozet": ins.summary(),
                "hotspot": ins.hotspots(top_n=10),
                "cagrilanmayan": ins.uncalled_functions(top_n=10),
                "kullanilmayan_import": ins.unused_imports(top_n=15),
                "docstring": ins.docstring_coverage(),
            },
            "ozet + hotspot + cagrilanmayan + kullanilmayan import + docstring",
        )

    def _f1_git_intel(self) -> Dict[str, Any]:
        try:
            from git_intel import GitIntel
        except ImportError as e:
            return _fail(f"GitPython yuklenemedi: {e}")
        try:
            gi = GitIntel(self.project_path)
        except Exception as e:
            return _fail(f"hedef proje git deposu degil ({e.__class__.__name__})")
        try:
            churn = gi.churn(top_n=10)
            yazarlar = gi.author_stats()
            return _ok(
                {"en_cok_degisen_dosya": churn, "yazar_istatistik": yazarlar},
                f"churn top10 + {len(yazarlar)} yazar",
            )
        except Exception as e:
            return _fail(f"git analizi hatasi: {e}")

    # ------------------------------------------------------------------
    # Faz 2 — Cross-risk (5 analizor, top-N fonksiyon)
    # ------------------------------------------------------------------

    def _run_phase2(self) -> None:
        from analyzer_context import AnalyzerContext

        ctx = AnalyzerContext(
            meta_path=self.meta_path,
            skip=[s for s in self.skip if s in AnalyzerContext.WEIGHTS],
            project_path=self.project_path,
        )
        if not ctx.load():
            for ad in ("reviewer", "predictor", "testgen"):
                self._results[ad] = _fail("metadata yuklenemedi")
            return
        self._top_functions = ctx.analyze_all(top_n=self.top_n)
        # Faz 2 icindeki 5 analizorun durumu (tek 5'li olarak raporlanir)
        aktif = [n for n in AnalyzerContext.WEIGHTS if n not in self.skip]
        self._results["cross_risk_5"] = _ok(
            {"fonksiyonlar": self._top_functions, "aktif_analizor": aktif},
            f"{len(self._top_functions)} fonksiyon x 5 analizor",
        )
        if not self._top_functions:
            self._results["cross_risk_5"] = _fail(
                "analiz edilebilir public fonksiyon bulunamadi"
            )

    # ------------------------------------------------------------------
    # Faz 3 — Hedef bazli (hedefler = Faz 2 top-N)
    # ------------------------------------------------------------------

    def _run_phase3(self) -> None:
        if not self._top_functions:
            for ad in (
                "dataflow",
                "cfg_analyzer",
                "impact",
                "rule_chain",
                "trend",
                "smart_risk",
            ):
                self._results[ad] = _fail("hedef yok (Faz 2 sonucu boş)")
            return
        self._step("dataflow", self._f3_dataflow)
        self._step("cfg_analyzer", self._f3_cfg)
        self._step("xref", self._f3_xref)
        self._step("impact", self._f3_impact)
        self._step("rule_chain", self._f3_rule_chain)
        self._step("trend", self._f3_trend)
        self._step("smart_risk", self._f3_smart_risk)

    def _f3_dataflow(self) -> Dict[str, Any]:
        from dataflow import DataFlowAnalyzer

        dosyalar = sorted(
            {
                t["file"]
                for t in self._top_functions
                if t.get("file") and t["file"] != "?"
            }
        )
        sonuclar = []
        for dosya in dosyalar[:5]:
            try:
                kod = Path(dosya).read_text(encoding="utf-8", errors="replace")
                dfa = DataFlowAnalyzer()
                dfa.analyze(kod)
                sonuclar.append(
                    {
                        "dosya": dosya,
                        "taint": dfa.find_taint_flows(),
                        "kullanilmayan": dfa.find_unused_vars(),
                        "use_before_def": dfa.find_use_before_def(),
                    }
                )
            except Exception as e:
                sonuclar.append({"dosya": dosya, "hata": str(e)})
        return _ok(sonuclar, f"{len(sonuclar)} dosya veri akisi analizi")

    def _f3_cfg(self) -> Dict[str, Any]:
        from cfg_analyzer import CFGAnalyzer

        dosyalar = sorted(
            {
                t["file"]
                for t in self._top_functions
                if t.get("file") and t["file"] != "?"
            }
        )
        sonuclar = []
        for dosya in dosyalar[:5]:
            try:
                kod = Path(dosya).read_text(encoding="utf-8", errors="replace")
                ca = CFGAnalyzer()
                cfg = ca.build(kod)
                sonuclar.append(
                    {
                        "dosya": dosya,
                        "basic_block": len(cfg.blocks),
                        "kenar": len(cfg.edges),
                        "mccabe": ca.complexity(),
                        "dead_code": ca.find_dead_code(),
                    }
                )
            except Exception as e:
                sonuclar.append({"dosya": dosya, "hata": str(e)})
        return _ok(sonuclar, f"{len(sonuclar)} dosya CFG analizi")

    def _f3_impact(self) -> Dict[str, Any]:
        from impact import ImpactAnalyzer

        ia = ImpactAnalyzer()
        if not ia.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        sonuclar = []
        for t in self._top_functions:
            try:
                sonuclar.append(ia.analyze(t["function"]))
            except Exception as e:
                sonuclar.append({"fonksiyon": t["function"], "hata": str(e)})
        return _ok(sonuclar, f"{len(sonuclar)} fonksiyon blast-radius")

    def _f3_rule_chain(self) -> Dict[str, Any]:
        from rule_chain import RuleChainEngine

        # Varsayilan kural dosyasi (varsa) — yoksa not doner
        adaylar = [
            Path("lib/coding_rules/rules_chain.yaml"),
            Path("rules_chain.yaml"),
        ]
        kural_dosyasi = next((p for p in adaylar if p.exists()), None)
        if kural_dosyasi is None:
            return _note(
                "rule_chain: kural dosyasi yok (rules_chain.yaml); `chain` komutuyla hedef bazli calistirilabilir"
            )
        rce = RuleChainEngine()
        if not rce.load_rules(str(kural_dosyasi)):
            return _fail(f"kural dosyasi yuklenemedi: {kural_dosyasi}")
        sonuclar = []
        for t in self._top_functions:
            try:
                sonuclar.append(
                    {
                        "fonksiyon": t["function"],
                        "tetiklenen": rce.evaluate(
                            {
                                "function": t["function"],
                                "combined_risk": t.get("combined_risk", 0),
                                "risk_level": t.get("risk_level", "low"),
                            }
                        ),
                    }
                )
            except Exception as e:
                sonuclar.append({"fonksiyon": t["function"], "hata": str(e)})
        return _ok(sonuclar, f"{len(sonuclar)} fonksiyon kural zinciri")

    def _f3_trend(self) -> Dict[str, Any]:
        from insights import TrendAnalyzer

        ta = TrendAnalyzer()
        if not ta.load(self.meta_path):
            return _fail("metadata yuklenemedi")
        sonuclar = []
        for t in self._top_functions:
            try:
                sonuclar.append(ta.get_complexity_trend(t["function"]))
            except Exception as e:
                sonuclar.append({"fonksiyon": t["function"], "hata": str(e)})
        return _ok(sonuclar, f"{len(sonuclar)} fonksiyon komplekslik trendi")

    def _f3_smart_risk(self) -> Dict[str, Any]:
        from smart_risk import SmartRiskModel

        srm = SmartRiskModel()
        sonuclar = []
        for t in self._top_functions:
            try:
                sonuclar.append(srm.evaluate(t, []))
            except Exception as e:
                sonuclar.append({"fonksiyon": t.get("function"), "hata": str(e)})
        return _ok(sonuclar, f"{len(sonuclar)} fonksiyon agirlikli+Bayesian risk")

    # ------------------------------------------------------------------
    # Faz 4 — LLM katmani
    # ------------------------------------------------------------------

    def _run_phase4(self) -> None:
        if self.llm:
            self._step("ai_interpreter", self._f4_ai_interpreter)
            self._results["self_consistency"] = _note(
                "LLM acik; self_consistency hedef bazli 3x oylama — `self-consistency <hedef>` komutuyla"
            )
        else:
            self._results["ai_interpreter"] = _note(
                "LLM kapali (KSCAN_LLM=1 ile acilir); LLM'siz modda calistirilmiyor"
            )
            self._results["self_consistency"] = _note(
                "LLM kapali + hedef bazli komut (3x LLM oylamasi) — `self-consistency <hedef>` ile"
            )

    def _f4_ai_interpreter(self) -> Dict[str, Any]:
        from ai_interpreter import AIRiskInterpreter

        ai = AIRiskInterpreter()
        try:
            girdi = {
                ad: (v["sonuc"] if v["sonuc"] is not None else {"not": v["not"]})
                for ad, v in self._results.items()
            }
            rapor = ai.analyze(girdi)
            donen = {
                "health_grade": getattr(rapor, "health_grade", "?"),
                "health_score": getattr(rapor, "health_score", 0.0),
                "executive_summary": getattr(rapor, "executive_summary", ""),
                "hidden_killers": getattr(rapor, "hidden_killers", []),
                "action_plan": getattr(rapor, "action_plan", []),
            }
            return _ok(donen, "LLM risk yorumu")
        except Exception as e:
            return _fail(f"LLM yorumu alinamadi: {e}")

    # ------------------------------------------------------------------
    # Yardimcilar
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # Sonuc on bellegi (kod degismedikce tarama aninda)
    # ------------------------------------------------------------------

    def _cache_key(self) -> str:
        """Metadata icerik hash'i + kural kitapligi hash'i + skip listesi.

        E6: kural degisikligi (YAML ekleme/duzenleme) de anahtari degistirir;
        yoksa eski kural bulgulari cache'ten donerdi.
        """
        import hashlib

        try:
            with open(self.meta_path, "rb") as f:
                h = hashlib.sha256(f.read()).hexdigest()[:32]
        except OSError:
            return ""
        return f"{h}:{self._rules_hash()}:{','.join(sorted(self.skip))}"

    def _rules_hash(self) -> str:
        """./data/rules/ kitapliginin deterministik icerik hash'i (bos dizin = '0')."""
        import hashlib

        kitaplik = Path("./data/rules")
        if not kitaplik.is_dir():
            return "0"
        digest = hashlib.sha256()
        try:
            for dosya in sorted(kitaplik.iterdir()):
                if dosya.is_file() and dosya.suffix in (".yaml", ".yml", ".json"):
                    digest.update(dosya.name.encode("utf-8"))
                    digest.update(dosya.read_bytes())
        except OSError:
            return "0"
        return digest.hexdigest()[:16]

    def _load_cache(self) -> Dict[str, Any]:
        try:
            with open(CACHE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, dict) else {}
        except (OSError, json.JSONDecodeError):
            return {}

    def _save_cache(self, key: str) -> None:
        try:
            data = self._load_cache()
            data[key] = {
                "analizorler": self._results,
                "top_functions": self._top_functions,
            }
            # Eski anahtarlari at (yalniz son 4 durum saklansin) — EKLENME sirasina
            # gore (dict/JSON sirali). sorted() YASAK: hash sirasi zamana bagli degil,
            # yeni anahtar "en eski" sanilip siliniyordu (23-10 10:26 dogrulandi).
            for eski in list(data.keys())[:-4]:
                data.pop(eski, None)
            Path(CACHE_PATH).parent.mkdir(parents=True, exist_ok=True)
            Path(CACHE_PATH).write_text(
                json.dumps(data, ensure_ascii=False), encoding="utf-8"
            )
        except OSError as e:
            logger.warning(f"Cache yazilamadi: {e}")

    def _step(self, ad: str, fn) -> None:
        """Tek analizori skip kontrolu + hata yakalama ile calistirir."""
        if ad in self.skip:
            self._results[ad] = _skip()
            return
        try:
            self._results[ad] = fn()
        except Exception as e:
            logger.debug(f"Analizor '{ad}' hatasi", exc_info=True)
            self._results[ad] = _fail(f"{e.__class__.__name__}: {e}")

    def _run_steps_parallel(self, adimlar: List[tuple]) -> None:
        """Analizorleri cekirdek basina 1 gorev olarak es zamanli calistirir.

        Her (ad, metot_adi) cifti ayri calisan surecte kosar; bosalan cekirdege
        siradaki gorev dinamik olarak atanir (ProcessPoolExecutor kuyrugu).
        Skip'li analizorler ana surecte isaretlenir, havuza verilmez.
        """
        kosulacak = []
        for ad, metot_adi in adimlar:
            if ad in self.skip:
                self._results[ad] = _skip()
            else:
                kosulacak.append((ad, metot_adi))
        if not kosulacak:
            return

        import os
        from concurrent.futures import ProcessPoolExecutor, as_completed

        workers = os.cpu_count() or 4
        with ProcessPoolExecutor(max_workers=workers) as pool:
            futures = {
                pool.submit(_worker_suite_step, self, metot_adi): ad
                for ad, metot_adi in kosulacak
            }
            for fut in as_completed(futures):
                ad = futures[fut]
                try:
                    self._results[ad] = fut.result()
                except Exception as e:
                    logger.debug(f"Analizor '{ad}' hatasi (paralel)", exc_info=True)
                    self._results[ad] = _fail(f"{e.__class__.__name__}: {e}")

    def _t(self, faz: str, fn) -> None:
        t0 = time.time()
        fn()
        self._phase_timings[faz] = round(time.time() - t0, 1)

    def _envanter(self) -> Dict[str, Any]:
        """26 resmi analizorun her birinin durumu (README §4 listesi)."""
        harita = {
            "reviewer": "cross_risk_5",
            "predictor": "cross_risk_5",
            "testgen": "cross_risk_5",
        }
        envanter = {}
        for ad in ANALYZER_26:
            kayit = self._results.get(harita.get(ad, ad))
            if kayit is None:
                envanter[ad] = _fail("calistirilamadi (beklenmeyen durum)")
            else:
                envanter[ad] = kayit
        # cross_risk_5 bilesik kaydi da ek
        if "cross_risk_5" in self._results:
            envanter["cross_risk_5"] = self._results["cross_risk_5"]
        sayac: Dict[str, int] = {}
        for v in envanter.values():
            sayac[v["durum"]] = sayac.get(v["durum"], 0) + 1
        return {"liste": envanter, "durum_sayisi": sayac}
