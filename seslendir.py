#!/usr/bin/env python3
"""Metni Türkçe seslendirir (Piper TTS, açık kaynak, çevrimdışı, ücretsiz).

Kullanım:
    python seslendir.py metin.txt
    python seslendir.py metin.txt --ses fettah --hiz 1.1

Çıktı: metin.wav (ses) ve metin.srt (paragraf altyazısı) aynı klasöre yazılır.
İlk çalıştırmada ses modeli (~60 MB) bir kez indirilir; sonra internet gerekmez.
Hiçbir şeyi yüklemez ya da yayınlamaz.
"""
import argparse
import os
import sys
import urllib.request
import wave
from pathlib import Path

try:
    from piper_tts import PiperVoice, SynthesisConfig
except ImportError:
    try:
        from piper import PiperVoice, SynthesisConfig
    except ImportError:
        sys.exit("Piper kurulu değil. Önce çalıştır:  pip install piper-tts")

SESLER = {
    "fahrettin": "tr/tr_TR/fahrettin/medium/tr_TR-fahrettin-medium",
    "fettah": "tr/tr_TR/fettah/medium/tr_TR-fettah-medium",
    "dfki": "tr/tr_TR/dfki/medium/tr_TR-dfki-medium",
}
KAYNAK = "https://huggingface.co/rhasspy/piper-voices/resolve/main/"
MODEL_KLASORU = Path.home() / ".yz-seslendirme"
# Paragraflar arası 0.6 sn sessizlik: anlatımda doğal nefes payı.
PARAGRAF_ARASI_SN = 0.6


def model_indir(ses):
    MODEL_KLASORU.mkdir(exist_ok=True)
    yol = SESLER[ses]
    ad = yol.split("/")[-1]
    hedef = MODEL_KLASORU / (ad + ".onnx")
    for uzanti in (".onnx", ".onnx.json"):
        dosya = MODEL_KLASORU / (ad + uzanti)
        if not dosya.exists():
            print(f"Ses modeli indiriliyor: {dosya.name} (yalnızca ilk sefer)")
            try:
                urllib.request.urlretrieve(KAYNAK + yol + uzanti, dosya)
            except Exception as e:
                if dosya.exists():
                    dosya.unlink()
                sys.exit(f"İndirilemedi ({e}). İnternet bağlantını kontrol et.")
    return hedef


def zaman(sn):
    ms = int(round(sn * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    ap = argparse.ArgumentParser(description="Türkçe metni seslendir.")
    ap.add_argument("metin", help="Seslendirilecek .txt dosyası (paragraflar boş satırla ayrılır)")
    ap.add_argument("--ses", choices=SESLER, default="fahrettin")
    ap.add_argument("--hiz", type=float, default=1.0, help="1.0 normal, 1.2 daha hızlı, 0.9 daha yavaş")
    a = ap.parse_args()

    metin = Path(a.metin).read_text(encoding="utf-8-sig")
    paragraflar = [p.strip().replace("\n", " ") for p in metin.split("\n\n") if p.strip()]
    if not paragraflar:
        sys.exit("Metin boş.")

    ses = PiperVoice.load(str(model_indir(a.ses)))
    ayar = SynthesisConfig(length_scale=1.0 / max(0.5, a.hiz))
    cikti = Path(a.metin).with_suffix(".wav")
    altyazi = Path(a.metin).with_suffix(".srt")

    with wave.open(str(cikti), "wb") as wf:
        ilk = True
        srt, t = [], 0.0
        for i, p in enumerate(paragraflar, 1):
            gecici = cikti.with_name(f".parca_{i}.wav")
            with wave.open(str(gecici), "wb") as pw:
                ses.synthesize_wav(p, pw, syn_config=ayar)
            with wave.open(str(gecici), "rb") as pr:
                if ilk:
                    wf.setparams(pr.getparams())
                    ilk = False
                kare = pr.readframes(pr.getnframes())
                hiz = pr.getframerate()
                sure = pr.getnframes() / hiz
                wf.writeframes(kare)
                wf.writeframes(b"\x00" * int(hiz * PARAGRAF_ARASI_SN) * pr.getsampwidth())
            os.remove(gecici)
            srt.append(f"{i}\n{zaman(t)} --> {zaman(t + sure)}\n{p}\n")
            t += sure + PARAGRAF_ARASI_SN
            print(f"  {i}/{len(paragraflar)} paragraf")
    altyazi.write_text("\n".join(srt), encoding="utf-8")
    print(f"Bitti: {cikti.name} ({t / 60:.1f} dk) ve {altyazi.name}")


if __name__ == "__main__":
    main()
