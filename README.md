# yz-seslendirme

Video metnini Türkçe seslendirir. Ücretsiz, açık kaynak (Piper TTS), kayıt ve API anahtarı yok. İlk çalıştırmadan sonra internetsiz çalışır.

## Kullanım (Windows)

1. Python kurulu olmalı: python.org/downloads ("Add to PATH" işaretli).
2. Metni bir `.txt` dosyasına yaz; paragrafları boş satırla ayır.
3. `.txt` dosyasını `seslendir.bat` üzerine sürükleyip bırak.

Aynı klasörde `metin.wav` (ses) ve `metin.srt` (altyazı) oluşur. Altyazıyı YouTube'a yükleyebilir ya da `yt-bolumler` becerisine verebilirsin.

Komut satırından: `python seslendir.py metin.txt --ses fettah --hiz 1.1`
Sesler: `fahrettin` (varsayılan), `fettah`, `dfki`.

## Not

YouTube, gerçekçi görünen yapay içerikte açıklama ister; yapay ses kullanılan anlatım videolarında Studio'daki "değiştirilmiş veya yapay içerik" sorusunu dürüstçe yanıtla. Ses modellerinin lisansı için Piper ses kartlarına bak.

## Lisans

MIT (bu depo). Piper ve ses modelleri kendi lisanslarıyla gelir.
