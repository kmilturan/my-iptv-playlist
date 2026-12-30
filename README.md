# my-iptv-playlist

![Auto Update](https://github.com/kmilturan/my-iptv-playlist/actions/workflows/autoupdate.yml/badge.svg)
![Tests](https://github.com/kmilturan/my-iptv-playlist/actions/workflows/tests.yml/badge.svg)

**Azerbaycan ve Türkiye** odaklı, otomatik güncellenen, `ffprobe` ile doğrulanmış, **logolu** ve **sıkıştırılmış XMLTV EPG** destekli IPTV yayın listesi oluşturucu.

- **Sıfır ek Python bağımlılığı** (tamamı standart kütüphane + `ffprobe`)
- **Çift liste çıktısı:** Hem yedekli (`playlist.m3u`) hem de her kanal için tek en iyi yayını içeren sade sürüm (`playlist_clean.m3u`)
- **Akıllı skorlama:** `HTTPS`, çözünürlük (`1080p > 720p > SD`), düşük gecikme (`ms`), kaynak önceliği ve ses/görüntü doğrulaması
- **`#EXTVLCOPT` koruma:** `Referer` ve `User-Agent` başlıkları hem test sırasında hem oynatıcı çıktısında korunur
- **Geo-block koruması:** GitHub Actions (`--mode ci`) ABD IP'sinden erişilemeyen ama daha önce doğrulanmış AZ/TR kanallarını silmek yerine korur
- **Sıkıştırılmış EPG:** Yalnızca listedeki kanalları içeren kompakt `epg.xml.gz`

---

## Hazır Bağlantılar (Oynatıcıya Eklenecek URL'ler)

| Dosya | Açıklama | URL |
|---|---|---|
| **`playlist.m3u`** | Ana liste — çalışan birincil + `(Ehtiyat)` yedek yayınlar *(eski bağlantılarla tam uyumlu)* | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist.m3u` |
| **`playlist_clean.m3u`** | Sade liste — her kanaldan yalnızca en yüksek skorlu 1 yayın | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist_clean.m3u` |
| **`epg.xml.gz`** | Yayın akışı (yalnızca listedeki kanallar, sıkıştırılmış XMLTV) | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/epg.xml.gz` |
| **[`STATUS.md`](STATUS.md)** | Anlık kanal sağlığı, çözünürlük, gecikme (`ms`) ve EPG kapsama raporu | Repo içi canlı tablo |

---

## Kanal Grupları

| Grup | İçerik |
|---|---|
| **Azərbaycan** | AzTV, İctimai TV, ATV Azərbaycan, Xəzər TV, ARB TV, Space TV, Baku TV, APA TV, Kanal S, Kəpəz TV, EL TV, Dünya TV, Ayaz TV, Azstar TV, Naxçıvan TV ve diğerleri |
| **Türkiyə** | TRT 1, ATV, Kanal D, Show TV, Star TV, NOW TV, TV8, Kanal 7, Beyaz TV, A2, Teve2, TLC, DMAX, TRT 2, TRT Türk, TRT Avaz, Avrupa kanalları (Euro D, Euro Star, Show Türk, ATV Avrupa, TV8 Int) |
| **İdman** | CBC Sport, İdman TV, TRT Spor, TRT Spor Yıldız, A Spor, TV8.5, HT Spor, Sports TV, FB TV, GS TV, beIN Sports Haber |
| **Xəbər** | TRT Haber, A Haber, CNN Türk, NTV, Habertürk, Haber Global, Halk TV, Sözcü TV, TGRT Haber, TV100, 24 TV, TVNET, Ülke TV, Bloomberg HT, Tele1, TRT World, ARB 24, CBC, Real TV, AnewZ TV |
| **Uşaq və Sənədli** | TRT Çocuk, TRT Belgesel, Cartoon Network, Spacetoon Türkiye ve ilgili kanallar |
| **Musiqi və Mədəniyyət** | Mədəniyyət TV, TRT Müzik, MTV Azerbaijan, Muz TV ve ilgili kanallar |
| **Digər** | Yukarıdaki kategorilere girmeyen doğrulanmış yerel/genel kanallar |

---

## Önerilen Oynatıcı Ayarları

### Televizo / TiviMate (Android TV / TV Box)
- **Playlist URL:** `playlist.m3u` veya `playlist_clean.m3u`
- **EPG URL:** `epg.xml.gz`
- **Video decoder:** Donanımsal (`HW`)
- **Tampon (Buffer):** Normal / Orta (2–3 sn)
- **Güncelleme aralığı:** 12–24 saat
- **User-Agent:** `VLC` veya `IPTVSmartersPlayer` *(kanal özelindeki `#EXTVLCOPT` başlıkları otomatik önceliklidir)*

### VLC Media Player (Bilgisayar / Mobil)
- **Ortam → Ağ Akışı Aç** bölümüne `playlist.m3u` URL'sini yapıştırın.
- Liste otomatik olarak gruplanmış şekilde açılır.

---

## Lokal Çalıştırma

Gereksinim: **Python 3.11+** ve `PATH` üzerinde **`ffprobe`** (`ffmpeg`).

```bash
# Tam doğrulama + logo + EPG (ev IP'nizden AZ/TR geo-kısıtlı kanallar da test edilir)
python scripts/build_playlist.py --mode local

# Hızlı deneme (ffprobe olmadan)
python scripts/build_playlist.py --no-probe --no-epg

# CI modu (daha önce doğrulanmış geo_protected kanalları korur)
python scripts/build_playlist.py --mode ci --workers 16 --timeout 7

# Bağımsız paralel M3U doğrulayıcı
python iptv_validator.py -i playlist.m3u -o playlist_verified.m3u --workers 16
```

`update_playlist.py` dosyası geriye dönük uyumluluk için korunmuştur ve doğrudan `scripts/build_playlist.py` çalıştırır.

---

## Proje Yapısı

```text
.
├── config/
│   ├── channels.json          # Kanal kataloğu, gruplar, alias'lar, EPG eşleştirmeleri ve filtreler
│   └── sources.json           # Öncelikli M3U, EPG ve logo kaynakları
├── scripts/
│   └── build_playlist.py      # Ana üretim hattı (parse, sınıflandır, probe, skorla, EPG kırp)
├── tests/
│   └── test_builder.py        # Birim testler
├── .github/workflows/
│   ├── autoupdate.yml         # 6 saatte bir otomatik güncelleme (güvenlik eşikli, force-push yok)
│   └── tests.yml              # Push / PR birim testleri
├── sources.txt                # İsteğe bağlı özel ek M3U kaynakları (geriye dönük uyumlu)
├── update_playlist.py         # Geriye dönük uyumlu başlatıcı
├── iptv_validator.py          # Paralel bağımsız M3U doğrulayıcı
├── playlist.m3u               # Ana yayın listesi (yedekli)
├── playlist_clean.m3u         # Sade yayın listesi (kanal başına 1 en iyi yayın)
├── epg.xml.gz                 # Sıkıştırılmış XMLTV EPG
├── STATUS.md                  # Canlı durum raporu
└── report.json                # Makine tarafından okunabilir rapor & geo-koruma önbelleği
```

### Yeni Kanal veya Kaynak Eklemek
- **Özel M3U kaynağı eklemek için:** `sources.txt` dosyasına satır başına bir URL eklemeniz veya `config/sources.json` dosyasına öncelik (`priority`) ile tanımlamanız yeterlidir.
- **Yeni kanal/alias tanımlamak için:** `config/channels.json` içine `id`, `name`, `group`, `aliases`, isteğe bağlı `epg_candidates`, `extra_urls` ve `geo_protected` alanlarını ekleyin.

---

## Testler

```bash
python -m unittest discover -s tests -v
```
