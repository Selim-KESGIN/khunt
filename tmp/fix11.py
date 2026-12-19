#!/usr/bin/env python3
"""i18n pass 11: embedder.py icin kalan Turkce metinler (temiz venv sonrasi)."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    "RTX 5090'da BGE-M3: ~3 GB VRAM, batch=32, ~200 kod piece/sn.":
        "On the RTX 5090: BGE-M3 ~3 GB VRAM, batch=32, ~200 code pieces/s.",
    "# HuggingFace Hub telemetri ve uyarilarini kapat (offline proje)":
        "# Disable HuggingFace Hub telemetry and warnings (offline project)",
    '"""Kod embedding motoru.': '"""Code embedding engine.',
    "BGE-M3 instruction-aware embedding uses.":
        "Uses instruction-aware BGE-M3 embedding.",
    '"""Modeli lazy yukle. GPU yoksa CPU\'ya otomatik fallback."""':
        '"""Load the model lazily. Fall back to CPU automatically when no GPU."""',
    'logger.info("LLM_DISABLED=1 — Embedder askiya alindi")':
        'logger.info("LLM_DISABLED=1 — Embedder suspended")',
    "# GPU kontrolu: CUDA yoksa CPU'ya gec":
        "# GPU check: switch to CPU when CUDA is missing",
    'logger.warning("CUDA bulunamadi, CPU moduna geciliyor")':
        'logger.warning("CUDA not found, switching to CPU mode")',
    'logger.info(f"Embedding model yukleniyor: {self.cfg.model_name} @ {device}")':
        'logger.info(f"loading embedding model: {self.cfg.model_name} @ {device}")',
    'logger.info(f"Model yuklendi ({time.time()-t0:.1f}s) | " f"device={device}, max_seq={self.cfg.max_seq_length}")':
        'logger.info(f"model loaded ({time.time()-t0:.1f}s) | " f"device={device}, max_seq={self.cfg.max_seq_length}")',
    '"""Kod parcalarini vektorlestir.': '"""Vectorize code pieces.',
    "batch_size: Batch boyutu (None = config'den).":
        "batch_size: Batch size (None = from config).",
    "adaptive: True ise GPU VRAM'e gore batch boyutunu ayarla.":
        "adaptive: If True, adjust batch size according to GPU VRAM.",
    'raise RuntimeError("Embedder askiyada (LLM_DISABLED=1)")':
        'raise RuntimeError("Embedder suspended (LLM_DISABLED=1)")',
    "# encode(batch_size=0) ValueError atar (23-10 10:18 dogrulandi)":
        "# encode(batch_size=0) raises ValueError (verified 23-10 10:18)",
    "# max(1, ...) kritik: empty VRAM <0,03 GB iken int() 0 doner,":
        "# max(1, ...) is critical: with <0.03 GB free VRAM int() returns 0,",
}


def main() -> int:
    degisen = 0
    for dosya in sorted((KOK / "khunt").rglob("*.py")):
        if "__pycache__" in str(dosya):
            continue
        satirlar = dosya.read_text(encoding="utf-8").splitlines(keepends=True)
        eski = list(satirlar)
        for i, satir in enumerate(satirlar):
            son = satir.rstrip("\n")
            anahtar = son.strip()
            if anahtar in DUSCELTME:
                girinti = len(son) - len(son.lstrip())
                satirlar[i] = " " * girinti + DUSCELTME[anahtar] + "\n"
        if satirlar != eski:
            dosya.write_text("".join(satirlar), encoding="utf-8")
            degisen += 1
    print(f"dosya degisti: {degisen}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
