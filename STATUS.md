# IPTV Yayın Listesi Durum Raporu

- **Son Güncelleme:** 2026-12-30 20:51 UTC
- **Çalışma Modu:** `ci`
- **Benzersiz Kanal:** 171
- **Toplam Kayıt (Yedekli):** 188
- **Taranan / Elenen:** 572 ham → 269 aday test → 95 çalışmayan elendi
- **EPG Kapsamı:** 47/171 kanal (**%27.5**)
- **EPG Program Sayısı:** 4099 (`epg.xml.gz`, 430.3 KB)

## Hızlı Bağlantılar

| Dosya | Açıklama | Raw URL |
|---|---|---|
| `playlist.m3u` | Ana liste (Yedekli) | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist.m3u` |
| `playlist_clean.m3u` | Sade liste (Her kanaldan 1 en iyi yayın) | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist_clean.m3u` |
| `epg.xml.gz` | Sıkıştırılmış XMLTV EPG | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/epg.xml.gz` |

## Gruplara Göre Dağılım

| Grup | Kayıt Sayısı |
|---|---:|
| Azərbaycan | 15 |
| Türkiyə | 27 |
| İdman | 8 |
| Xəbər | 29 |
| Uşaq və Sənədli | 6 |
| Musiqi və Mədəniyyət | 17 |
| Digər | 86 |

## Kalite Dağılımı (Benzersiz Kanallar)

| Kalite | Kanal Sayısı |
|---|---:|
| 720p | 75 |
| Geo-Korumalı | 15 |
| 1080p+ | 69 |
| SD (<720p) | 12 |

## Kanal Detayları

| Grup | Kanal | TVG-ID | Kaynak | Çözünürlük | Gecikme (ms) | EPG |
|---|---|---|---|---:|---:|---|
| Azərbaycan | AzTV | `AzTV.az` | `iptv_org_az` | 720p | 1762 | `iptvx_lite:aztv` |
| Azərbaycan | İctimai TV | `IctimaiTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:ictimai-tv` |
| Azərbaycan | ATV Azərbaycan | `AzadTV.az` | `dearbulut_az` | 1080p | 4205 | - |
| Azərbaycan | Xəzər TV | `XezerTV.az` | `curated_fallback` | 1080p | 1569 | `iptvx_lite:xezer` |
| Azərbaycan | ARB TV | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Space TV | `SpaceTV.az` | `iptv_org_az` | 1080p | 1656 | - |
| Azərbaycan | Baku TV | `BakuTV.az` | `free_tv_az` | 1080p | 4453 | - |
| Azərbaycan | Kanal S | `KanalS.az` | `free_tv_az` | 1080p | 4710 | - |
| Azərbaycan | Kəpəz TV | `KapazTV.az` | `iptv_org_az` | 540p | 1604 | - |
| Azərbaycan | EL TV | `ELTV.az` | `iptv_org_az` | 360p | 5531 | - |
| Azərbaycan | Dünya TV | `DunyaTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Ayaz TV | `AyazTV.az` | `qazim_all` | 720p | 2368 | - |
| Azərbaycan | Azstar TV | `AzstarTV.az` | `free_tv_az` | 1080p | 670 | - |
| Azərbaycan | Vilayət TV | `VilayetTV.az` | `iptv_org_az` | 720p | 2005 | - |
| Azərbaycan | Show Plus TV | `ShowPlusTV.az` | `iptv_org_az` | 1080p | 821 | - |
| Türkiyə | TRT 1 | `TRT1.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | ATV | `ATV.tr` | `iptv_org_tr` | 1080p | 4302 | `iptvx_lite:atv-hd-tr` |
| Türkiyə | ATV (Ehtiyat) | `ATV.tr` | `dearbulut_tr` | 360p | 1246 | `iptvx_lite:atv-hd-tr` |
| Türkiyə | Kanal D | `KanalD.tr` | `qazim_all` | 1080p | 1626 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Kanal D (Ehtiyat) | `KanalD.tr` | `dearbulut_tr` | 1080p | 5414 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Show TV | `ShowTV.tr` | `dearbulut_tr` | 1080p | 4850 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Show TV (Ehtiyat) | `ShowTV.tr` | `qazim_all` | 1080p | 1559 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Star TV | `StarTV.tr` | `dearbulut_tr` | 720p | 1818 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | Star TV (Ehtiyat) | `StarTV.tr` | `qazim_all` | 720p | 5191 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | NOW TV | `NOWTV.tr` | `iptv_org_tr` | 720p | 5535 | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | NOW TV (Ehtiyat) | `NOWTV.tr` | `dearbulut_tr` | 720p | 8353 | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | TV8 | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | Beyaz TV | `BeyazTV.tr` | `dearbulut_tr` | 1080p | 5964 | `iptv_epg_tr:BEYAZTV.tr` |
| Türkiyə | A2 | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | Teve2 | `Teve2.tr` | `rideordie16_tr` | 720p | 1686 | `iptv_epg_tr:Teve2.tr` |
| Türkiyə | TLC | `TLC.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TLC.tr` |
| Türkiyə | DMAX | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | 360 TV | `360.tr` | `dearbulut_tr` | 1080p | 2690 | `iptv_epg_tr:360.tr` |
| Türkiyə | TRT 2 | `TRT2.tr` | `rideordie16_tr` | 720p | 1687 | `iptv_epg_tr:TRT2.tr` |
| Türkiyə | TRT 2 (Ehtiyat) | `TRT2.tr` | `free_tv_tr` | 720p | 8692 | `iptv_epg_tr:TRT2.tr` |
| Türkiyə | TRT Türk | `TRTTurk.tr` | `rideordie16_tr` | 720p | 1666 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Türk (Ehtiyat) | `TRTTurk.tr` | `free_tv_tr` | 360p | 8460 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Avaz | `TRTAvaz.tr` | `rideordie16_tr` | 720p | 1858 | `iptvx_lite:trt-avaz` |
| Türkiyə | TRT Avaz (Ehtiyat) | `TRTAvaz.tr` | `free_tv_tr` | 720p | 9190 | `iptvx_lite:trt-avaz` |
| Türkiyə | Euro Star | `EuroStar.tr` | `dearbulut_tr` | 720p | 3542 | - |
| Türkiyə | Euro D | `EuroD.tr` | `rideordie16_tr` | 720p | 1780 | - |
| Türkiyə | Euro D (Ehtiyat) | `EuroD.tr` | `qazim_all` | 240p | 5604 | - |
| İdman | CBC Sport | `CBCSport.az` | `iptv_org_az` | 1080p | 3414 | `iptvx_lite:cbc-sport` |
| İdman | İdman TV | `IdmanTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:idman` |
| İdman | TRT Spor | `TRTSpor.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRTSPOR.tr` |
| İdman | TRT Spor Yıldız | `TRTSporYildiz.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRTSPORYILDIZ.tr` |
| İdman | A Spor | `ASpor.tr` | `dearbulut_tr` | 1080p | 10103 | `iptvx_lite:a-spor-tr` |
| İdman | TV8.5 | `TV85.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8,5.tr` |
| İdman | HT Spor | `HTSpor.tr` | `dearbulut_tr` | 1080p | 5710 | `iptv_epg_tr:HTSPOR.tr` |
| İdman | FB TV | `FBTV.tr` | `rideordie16_tr` | 720p | 3484 | `iptv_epg_tr:FBTV.tr` |
| Xəbər | ARB 24 | `ARB24.az` | `dearbulut_az` | 1080p | 1511 | - |
| Xəbər | CBC | `CBC.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:cbc-az` |
| Xəbər | Real TV | `RealTV.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | TRT Haber | `TRTHaber.tr` | `rideordie16_tr` | 720p | 1418 | `iptvx_lite:trt-haber-hd` |
| Xəbər | TRT Haber (Ehtiyat) | `TRTHaber.tr` | `free_tv_tr` | 720p | 6828 | `iptvx_lite:trt-haber-hd` |
| Xəbər | A Haber | `AHaber.tr` | `dearbulut_tr` | 1080p | 10660 | `iptvx_lite:a-haber-tr` |
| Xəbər | CNN Türk | `CNNTurk.tr` | `dearbulut_tr` | 1080p | 3380 | `iptvx_lite:cnn-turk` |
| Xəbər | NTV | `NTV.tr` | `dearbulut_tr` | 1080p | 6733 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | NTV (Ehtiyat) | `NTV.tr` | `rideordie16_tr` | 720p | 2114 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | Habertürk | `HaberturkTV.tr` | `dearbulut_tr` | 1080p | 3204 | `iptv_epg_tr:HABERTURK.tr` |
| Xəbər | Haber Global | `HaberGlobal.tr` | `rideordie16_tr` | 720p | 756 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Haber Global (Ehtiyat) | `HaberGlobal.tr` | `dearbulut_tr` | 720p | 2133 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Halk TV | `HalkTV.tr` | `rideordie16_tr` | 1080p | 1806 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | Halk TV (Ehtiyat) | `HalkTV.tr` | `dearbulut_tr` | 1080p | 5914 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | TGRT Haber | `TGRTHaber.tr` | `dearbulut_tr` | 720p | 2029 | `iptv_epg_tr:TGRTHaber.tr` |
| Xəbər | 24 TV | `24TV.tr` | `dearbulut_tr` | 1080p | 1802 | `iptv_epg_tr:KANAL24.tr` |
| Xəbər | Bloomberg HT | `BloombergHT.tr` | `dearbulut_tr` | 1080p | 3793 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | Bloomberg HT (Ehtiyat) | `BloombergHT.tr` | `iptv_org_tr` | 720p | 4461 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | TRT World | `TRTWorld.tr` | `free_tv_tr` | 1080p | 5018 | `iptv_epg_tr:TRTWorld.tr` |
| Xəbər | AS TV | `ASTV.tr` | `dearbulut_tr` | 1080p | 4456 | - |
| Xəbər | CNBC-e | `CNBCe.tr` | `dearbulut_tr` | 1080p | 10353 | - |
| Xəbər | DHA | `DHA.tr` | `dearbulut_tr` | 720p | 3464 | - |
| Xəbər | Ekoturk | `Ekoturk.tr` | `dearbulut_tr` | 720p | 7611 | `epgshare_tr1:EKOTÜRK.tr` |
| Xəbər | Finans Turk TV | `FinansTurkTV.tr` | `dearbulut_tr` | 720p | 859 | - |
| Xəbər | Flash Haber TV | `FlashHaberTV.tr` | `dearbulut_tr` | 1080p | 7748 | - |
| Xəbər | Haber61 TV | `Haber61TV.tr` | `dearbulut_tr` | 720p | 5879 | - |
| Xəbər | Life TV | `LifeTV.tr` | `dearbulut_tr` | 1080p | 3816 | - |
| Xəbər | OlayTurk TV | `OlayTurkTV.tr` | `dearbulut_tr` | 1080p | 4212 | - |
| Xəbər | TurkHaber TV | `TurkHaberTV.tr` | `dearbulut_tr` | 1080p | 3296 | - |
| Uşaq və Sənədli | TRT Çocuk | `TRTCocuk.tr` | `free_tv_tr` | 720p | 6112 | `iptvx_lite:trt-cocuk-tr` |
| Uşaq və Sənədli | TRT Çocuk (Ehtiyat) | `TRTCocuk.tr` | `rideordie16_tr` | 720p | 1524 | `iptvx_lite:trt-cocuk-tr` |
| Uşaq və Sənədli | Cartoon Network | `CartoonNetwork.tr` | `dearbulut_tr` | 1080p | 1150 | `iptvx_lite:cartoon-network` |
| Uşaq və Sənədli | Spacetoon Türkiye | `SpacetoonTurkey.tr` | `dearbulut_tr` | 720p | 4161 | - |
| Uşaq və Sənədli | Minika Go | `MinikaGo.tr` | `dearbulut_tr` | 720p | 7818 | `epgshare_tr1:MİNİKA.GO.tr` |
| Uşaq və Sənədli | TRT Diyanet Cocuk | `TRTDiyanetCocuk.tr` | `dearbulut_tr` | 720p | 8101 | - |
| Musiqi və Mədəniyyət | Mədəniyyət TV | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | TRT Müzik | `TRTMuzik.tr` | `rideordie16_tr` | 720p | 598 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | TRT Müzik (Ehtiyat) | `TRTMuzik.tr` | `free_tv_tr` | 720p | 6190 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | Dream Turk | `DreamTurk.tr` | `dearbulut_tr` | 240p | 7065 | - |
| Musiqi və Mədəniyyət | Kral Pop TV | `KralPopTV.tr` | `dearbulut_tr` | 720p | 5344 | - |
| Musiqi və Mədəniyyət | Luys TV | `LuysTV.tr` | `dearbulut_tr` | 1080p | 6743 | - |
| Musiqi və Mədəniyyət | Med Muzik | `MedMuzik.tr` | `dearbulut_tr` | 1080p | 1252 | - |
| Musiqi və Mədəniyyət | Number 1 Ask | `Number1Ask.tr` | `dearbulut_tr` | 720p | 2985 | - |
| Musiqi və Mədəniyyət | Number 1 Damar | `Number1Damar.tr` | `dearbulut_tr` | 720p | 2844 | - |
| Musiqi və Mədəniyyət | Number 1 Dance | `Number1Dance.tr` | `dearbulut_tr` | 720p | 3288 | - |
| Musiqi və Mədəniyyət | Number 1 TV | `Number1TV.tr` | `dearbulut_tr` | 720p | 2851 | - |
| Musiqi və Mədəniyyət | Power Dance | `PowerDance.tr` | `dearbulut_tr` | 1080p | 3483 | - |
| Musiqi və Mədəniyyət | Power Love | `PowerLove.tr` | `dearbulut_tr` | 1080p | 3645 | - |
| Musiqi və Mədəniyyət | PowerTurk Akustik | `PowerTurkAkustik.tr` | `dearbulut_tr` | 1080p | 3785 | - |
| Musiqi və Mədəniyyət | PowerTurk Slow | `PowerTurkSlow.tr` | `dearbulut_tr` | 1080p | 3422 | - |
| Musiqi və Mədəniyyət | PowerTurk Taptaze | `PowerTurkTaptaze.tr` | `dearbulut_tr` | 1080p | 3296 | - |
| Musiqi və Mədəniyyət | Radyo Gunes | `RadyoGunes.tr` | `dearbulut_tr` | 360p | 2096 | - |
| Digər | 4U TV | `4UTV.tr` | `dearbulut_tr` | 720p | 2137 | - |
| Digər | Afroturk TV | `AfroturkTV.tr` | `dearbulut_tr` | 1080p | 3227 | - |
| Digər | Agro TV | `AgroTV.tr` | `dearbulut_tr` | 360p | 9516 | - |
| Digər | Aksu TV | `AksuTV.tr` | `dearbulut_tr` | 720p | 4485 | - |
| Digər | Al Zahra TV Turkish | `AlZahraTVTurkish.tr` | `dearbulut_tr` | 720p | 4608 | - |
| Digər | Altas TV | `AltasTV.tr` | `dearbulut_tr` | 720p | 3286 | - |
| Digər | Anadolu Net TV | `AnadoluNetTV.tr` | `dearbulut_tr` | 1080p | 4510 | - |
| Digər | ATV Alanya | `ATVAlanya.tr` | `dearbulut_tr` | 1080p | 4331 | - |
| Digər | BBC First Turkiye | `BBCFirst.uk` | `iptv_org_tr` | 1080p | 1128 | - |
| Digər | Benguturk TV | `BenguturkTV.tr` | `dearbulut_tr` | 720p | 2684 | - |
| Digər | Bi Kanal | `BiKanal.tr` | `dearbulut_tr` | 1080p | 6218 | - |
| Digər | Bric ve Satranc TV | `BricveSatrancTV.tr` | `dearbulut_tr` | 480p | 923 | - |
| Digər | BRTV | `BRTV.tr` | `dearbulut_tr` | 720p | 4041 | - |
| Digər | Cay TV | `CayTV.tr` | `dearbulut_tr` | 720p | 3266 | - |
| Digər | Ciftci TV | `CiftciTV.tr` | `dearbulut_tr` | 720p | 4856 | - |
| Digər | Cine 1 | `Cine1.tr` | `dearbulut_tr` | 1080p | 3352 | - |
| Digər | Cine 5 TV | `Cine5TV.tr` | `dearbulut_tr` | 720p | 3064 | - |
| Digər | Deniz Postasi TV | `DenizPostasiTV.tr` | `dearbulut_tr` | 720p | 4588 | - |
| Digər | Diyanet TV | `DiyanetTV.tr` | `dearbulut_tr` | 1080p | 5908 | - |
| Digər | Diyar TV | `DiyarTV.tr` | `dearbulut_tr` | 720p | 4037 | - |
| Digər | Dost TV | `DostTV.tr` | `dearbulut_tr` | 576p | 2421 | - |
| Digər | Edessa TV | `EdessaTV.tr` | `dearbulut_tr` | 1080p | 2430 | - |
| Digər | Elsharq TV | `ElsharqTV.tr` | `dearbulut_tr` | 720p | 2810 | - |
| Digər | ERTV | `ERTV.tr` | `dearbulut_tr` | 1080p | 4160 | - |
| Digər | ES TV | `ESTV.tr` | `dearbulut_tr` | 720p | 4045 | - |
| Digər | ETV Kayseri | `ETVKayseri.tr` | `dearbulut_tr` | 720p | 4170 | - |
| Digər | ETV Manisa | `ETVManisa.tr` | `dearbulut_tr` | 1080p | 3252 | - |
| Digər | Fortuna TV | `FortunaTV.tr` | `dearbulut_tr` | 1080p | 3327 | - |
| Digər | Grand Cinema | `GrandCinema.tr` | `dearbulut_tr` | 720p | 2059 | - |
| Digər | Hunat TV | `HunatTV.tr` | `dearbulut_tr` | 720p | 4399 | - |
| Digər | Icel TV | `IcelTV.tr` | `dearbulut_tr` | 1080p | 3258 | - |
| Digər | Ilke TV | `IlkeTV.tr` | `dearbulut_tr` | 1080p | 2237 | - |
| Digər | Kanal 12 | `Kanal12.tr` | `dearbulut_tr` | 720p | 4040 | - |
| Digər | Kanal 15 | `Kanal15.tr` | `dearbulut_tr` | 720p | 4237 | - |
| Digər | Kanal 23 | `Kanal23.tr` | `dearbulut_tr` | 480p | 4759 | - |
| Digər | Kanal 26 | `Kanal26.tr` | `dearbulut_tr` | 720p | 4193 | - |
| Digər | Kanal 32 | `Kanal32.tr` | `dearbulut_tr` | 720p | 3169 | - |
| Digər | Kanal 58 | `Kanal58.tr` | `dearbulut_tr` | 720p | 4172 | - |
| Digər | Kanal 7 Avrupa | `Kanal7Avrupa.tr` | `dearbulut_tr` | 1080p | 2734 | - |
| Digər | Kanal D Drama | `KanalDDrama.tr` | `dearbulut_tr` | 360p | 3051 | - |
| Digər | Kanal Firat | `KanalFirat.tr` | `dearbulut_tr` | 720p | 4097 | - |
| Digər | Kanal V | `KanalV.tr` | `dearbulut_tr` | 720p | 3990 | - |
| Digər | Kay TV | `KayTV.tr` | `dearbulut_tr` | 720p | 4330 | - |
| Digər | Kayi TV | `KayiTV.tr` | `dearbulut_tr` | 1080p | 2977 | - |
| Digər | Kent Turk | `KentTurk.tr` | `dearbulut_tr` | 1080p | 4051 | - |
| Digər | Kocaeli TV | `KocaeliTV.tr` | `dearbulut_tr` | 1080p | 3362 | - |
| Digər | Konya Olay TV | `KonyaOlayTV.tr` | `dearbulut_tr` | 720p | 3782 | - |
| Digər | Koza TV | `KozaTV.tr` | `dearbulut_tr` | 1080p | 3308 | - |
| Digər | Lalegul TV | `LalegulTV.tr` | `dearbulut_tr` | 720p | 5410 | - |
| Digər | Line TV | `LineTV.tr` | `dearbulut_tr` | 720p | 3377 | `epgshare_tr1:LINETV.tr` |
| Digər | MaviKaradeniz TV | `MaviKaradenizTV.tr` | `dearbulut_tr` | 720p | 4045 | - |
| Digər | Meltem TV | `MeltemTV.tr` | `dearbulut_tr` | 720p | 3924 | - |
| Digər | Mercan TV | `MercanTV.tr` | `dearbulut_tr` | 576p | 4245 | - |
| Digər | Moj TV | `MojTV.tr` | `dearbulut_tr` | 720p | 2147 | - |
| Digər | MTurk TV | `MTurkTV.tr` | `dearbulut_tr` | 720p | 3270 | - |
| Digər | OBB TV | `OBBTV.tr` | `dearbulut_tr` | 1080p | 7657 | - |
| Digər | On4 TV | `On4TV.tr` | `dearbulut_tr` | 720p | 4039 | - |
| Digər | Pati TV | `PatiTV.tr` | `dearbulut_tr` | 1080p | 2923 | - |
| Digər | Persiana Turkiye | `PersianaTurkiye.fr` | `iptv_org_tr` | 720p | 2160 | - |
| Digər | Power TV | `PowerTV.tr` | `dearbulut_tr` | 1080p | 4440 | - |
| Digər | Power TV (Turkiye) (Ehtiyat) | `PowerTV.tr` | `iptv_org_tr` | 1080p | 6964 | - |
| Digər | PowerTurk TV | `PowerTurkTV.tr` | `dearbulut_tr` | 1080p | 4593 | - |
| Digər | Saban TV | `SabanTV.tr` | `dearbulut_tr` | 720p | 1871 | - |
| Digər | Sat 7 Turk | `Sat7Turk.cy` | `iptv_org_tr` | 720p | 4201 | - |
| Digər | Sercem TV | `SercemTV.tr` | `dearbulut_tr` | 1080p | 2352 | - |
| Digər | Sun RTV | `SunRTV.tr` | `dearbulut_tr` | 720p | 4052 | - |
| Digər | TBMM TV | `TBMMTV.tr` | `dearbulut_tr` | 720p | 4809 | - |
| Digər | Tempo TV | `TempoTV.tr` | `dearbulut_tr` | 720p | 4225 | - |
| Digər | Tivi 6 | `Tivi6.tr` | `dearbulut_tr` | 720p | 4051 | - |
| Digər | Ton TV | `TonTV.tr` | `dearbulut_tr` | 1080p | 4338 | - |
| Digər | Trabzon Buyuksehir Belediyesi TV | `TrabzonBuyuksehirBelediyesiTV.tr` | `dearbulut_tr` | 1080p | 2633 | - |
| Digər | TRT Arabi | `TRTArabi.tr` | `free_tv_tr` | 1080p | 5858 | - |
| Digər | TRT EBA Ortaokul | `extra-trtebaortaokul.tr` | `free_tv_tr` | 720p | 2249 | - |
| Digər | TRT Kurdî | `TRTKurdi.tr` | `free_tv_tr` | 720p | 6096 | - |
| Digər | TV 1 | `TV1.tr` | `dearbulut_tr` | 720p | 3447 | - |
| Digər | TV 264 | `TV264.tr` | `dearbulut_tr` | 1080p | 6878 | - |
| Digər | TV 4 | `TV4.tr` | `dearbulut_tr` | 1080p | 2445 | `iptvx_lite:tv4-ternopil` |
| Digər | TV 41 | `TV41.tr` | `dearbulut_tr` | 720p | 4501 | - |
| Digər | TV 42 | `TV42.tr` | `dearbulut_tr` | 480p | 2803 | - |
| Digər | TV 52 | `TV52.tr` | `dearbulut_tr` | 720p | 3297 | - |
| Digər | TV Den | `TVDen.tr` | `dearbulut_tr` | 468p | 2653 | - |
| Digər | Urfa Natik TV | `UrfaNatikTV.tr` | `dearbulut_tr` | 1080p | 4592 | - |
| Digər | Van 65 TV | `Van65TV.tr` | `dearbulut_tr` | 720p | 4023 | - |
| Digər | Vav TV | `VavTV.tr` | `dearbulut_tr` | 1080p | 7798 | - |
| Digər | YOL TV | `YOLTV.de` | `iptv_org_tr` | 720p | 2519 | - |
| Digər | Zarok TV | `ZarokTV.tr` | `dearbulut_tr` | 1080p | 2743 | - |
