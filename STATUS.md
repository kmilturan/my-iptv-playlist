# IPTV Yayın Listesi Durum Raporu

- **Son Güncelleme:** 2026-12-31 06:58 UTC
- **Çalışma Modu:** `ci`
- **Benzersiz Kanal:** 174
- **Toplam Kayıt (Yedekli):** 203
- **Taranan / Elenen:** 692 ham → 287 aday test → 82 çalışmayan elendi
- **EPG Kapsamı:** 46/174 kanal (**%26.4**)
- **EPG Program Sayısı:** 4117 (`epg.xml.gz`, 447.9 KB)

## Hızlı Bağlantılar

| Dosya | Açıklama | Raw URL |
|---|---|---|
| `playlist.m3u` | Ana liste (Yedekli) | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist.m3u` |
| `playlist_clean.m3u` | Sade liste (Her kanaldan 1 en iyi yayın) | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist_clean.m3u` |
| `epg.xml.gz` | Sıkıştırılmış XMLTV EPG | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/epg.xml.gz` |

## Gruplara Göre Dağılım

| Grup | Kayıt Sayısı |
|---|---:|
| Azərbaycan | 22 |
| Türkiyə | 29 |
| İdman | 12 |
| Xəbər | 28 |
| Uşaq və Sənədli | 6 |
| Musiqi və Mədəniyyət | 18 |
| Digər | 88 |

## Kalite Dağılımı (Benzersiz Kanallar)

| Kalite | Kanal Sayısı |
|---|---:|
| 720p | 71 |
| Geo-Korumalı | 21 |
| 1080p+ | 67 |
| SD (<720p) | 15 |

## Kanal Detayları

| Grup | Kanal | TVG-ID | Kaynak | Çözünürlük | Gecikme (ms) | EPG |
|---|---|---|---|---:|---:|---|
| Azərbaycan | AzTV | `AzTV.az` | `iptv_org_az` | 720p | 1299 | `iptvx_lite:aztv` |
| Azərbaycan | AzTV (Ehtiyat) | `AzTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:aztv` |
| Azərbaycan | İctimai TV | `IctimaiTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:ictimai-tv` |
| Azərbaycan | ATV Azərbaycan | `AzadTV.az` | `dearbulut_az` | 1080p | 4258 | - |
| Azərbaycan | Xəzər TV | `XezerTV.az` | `custom_1` | 1080p | 975 | `iptvx_lite:xezer` |
| Azərbaycan | Xəzər TV (Ehtiyat) | `XezerTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:xezer` |
| Azərbaycan | ARB TV | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | ARB TV (Ehtiyat) | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Space TV | `SpaceTV.az` | `iptv_org_az` | 1080p | 914 | - |
| Azərbaycan | Baku TV | `BakuTV.az` | `free_tv_az` | 1080p | 2834 | - |
| Azərbaycan | APA TV | `APATV.az` | `custom_1` | 1080p | 3959 | - |
| Azərbaycan | Kanal S | `KanalS.az` | `free_tv_az` | 1080p | 4975 | - |
| Azərbaycan | Kəpəz TV | `KapazTV.az` | `iptv_org_az` | 540p | 9010 | - |
| Azərbaycan | EL TV | `ELTV.az` | `iptv_org_az` | 360p | 6050 | - |
| Azərbaycan | Dünya TV | `DunyaTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Ayaz TV | `AyazTV.az` | `custom_1` | 1080p | 1291 | - |
| Azərbaycan | Ayaz TV (Ehtiyat) | `AyazTV.az` | `qazim_all` | 720p | 2848 | - |
| Azərbaycan | Azstar TV | `AzstarTV.az` | `free_tv_az` | 1080p | 884 | - |
| Azərbaycan | Azstar TV (Ehtiyat) | `AzstarTV.az` | `custom_1` | 1080p | 780 | - |
| Azərbaycan | Vilayət TV | `VilayetTV.az` | `iptv_org_az` | 720p | 2383 | - |
| Azərbaycan | Ses TV | `SesTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Show Plus TV | `ShowPlusTV.az` | `iptv_org_az` | 1080p | 867 | - |
| Türkiyə | TRT 1 | `TRT1.tr` | `rideordie16_tr` | 720p | 2158 | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | TRT 1 (Ehtiyat) | `TRT1.tr` | `free_tv_tr` | 360p | 7362 | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | ATV | `ATV.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:atv-hd-tr` |
| Türkiyə | Kanal D | `KanalD.tr` | `qazim_all` | 1080p | 2392 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Kanal D (Ehtiyat) | `KanalD.tr` | `dearbulut_tr` | 1080p | 7610 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Show TV | `ShowTV.tr` | `dearbulut_tr` | 1080p | 3480 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Show TV (Ehtiyat) | `ShowTV.tr` | `qazim_all` | 1080p | 2050 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Star TV | `StarTV.tr` | `dearbulut_tr` | 720p | 2392 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | Star TV (Ehtiyat) | `StarTV.tr` | `qazim_all` | 720p | 5731 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | NOW TV | `NOWTV.tr` | `iptv_org_tr` | 720p | 5597 | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | NOW TV (Ehtiyat) | `NOWTV.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | TV8 | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | TV8 (Ehtiyat) | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | Beyaz TV | `BeyazTV.tr` | `dearbulut_tr` | 1080p | 6774 | `iptv_epg_tr:BEYAZTV.tr` |
| Türkiyə | A2 | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | A2 (Ehtiyat) | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | Teve2 | `Teve2.tr` | `custom_1` | 720p | 5764 | `iptv_epg_tr:Teve2.tr` |
| Türkiyə | TLC | `TLC.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TLC.tr` |
| Türkiyə | DMAX | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | DMAX (Ehtiyat) | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | 360 TV | `360.tr` | `dearbulut_tr` | 1080p | 2651 | `iptv_epg_tr:360.tr` |
| Türkiyə | TRT 2 | `TRT2.tr` | `rideordie16_tr` | 720p | 1505 | `iptv_epg_tr:TRT2.tr` |
| Türkiyə | TRT 2 (Ehtiyat) | `TRT2.tr` | `free_tv_tr` | 720p | 7020 | `iptv_epg_tr:TRT2.tr` |
| Türkiyə | TRT Türk | `TRTTurk.tr` | `rideordie16_tr` | 720p | 402 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Türk (Ehtiyat) | `TRTTurk.tr` | `free_tv_tr` | 360p | 6690 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Avaz | `TRTAvaz.tr` | `rideordie16_tr` | 720p | 1395 | `iptvx_lite:trt-avaz` |
| Türkiyə | TRT Avaz (Ehtiyat) | `TRTAvaz.tr` | `free_tv_tr` | 720p | 8169 | `iptvx_lite:trt-avaz` |
| Türkiyə | Euro D | `EuroD.tr` | `custom_1` | 720p | 6126 | - |
| Türkiyə | Euro D (Ehtiyat) | `EuroD.tr` | `qazim_all` | 240p | 7088 | - |
| İdman | CBC Sport | `CBCSport.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:cbc-sport` |
| İdman | CBC Sport (Ehtiyat) | `CBCSport.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:cbc-sport` |
| İdman | İdman TV | `IdmanTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:idman` |
| İdman | TRT Spor | `TRTSpor.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRTSPOR.tr` |
| İdman | TRT Spor (Ehtiyat) | `TRTSpor.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRTSPOR.tr` |
| İdman | TRT Spor Yıldız | `TRTSporYildiz.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRTSPORYILDIZ.tr` |
| İdman | TRT Spor Yıldız (Ehtiyat) | `TRTSporYildiz.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRTSPORYILDIZ.tr` |
| İdman | A Spor | `ASpor.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:a-spor-tr` |
| İdman | A Spor (Ehtiyat) | `ASpor.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:a-spor-tr` |
| İdman | TV8.5 | `TV85.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8,5.tr` |
| İdman | HT Spor | `HTSpor.tr` | `dearbulut_tr` | 1080p | 7808 | `iptv_epg_tr:HTSPOR.tr` |
| İdman | FB TV | `FBTV.tr` | `rideordie16_tr` | 720p | 3985 | `iptv_epg_tr:FBTV.tr` |
| Xəbər | ARB 24 | `ARB24.az` | `dearbulut_az` | 1080p | 934 | - |
| Xəbər | ARB 24 (Ehtiyat) | `ARB24.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | CBC | `CBC.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:cbc-az` |
| Xəbər | Real TV | `RealTV.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | AnewZ TV | `AnewZTV.az` | `custom_1` | 1080p | 3130 | - |
| Xəbər | TRT Haber | `TRTHaber.tr` | `free_tv_tr` | 720p | 4846 | `iptvx_lite:trt-haber-hd` |
| Xəbər | TRT Haber (Ehtiyat) | `TRTHaber.tr` | `rideordie16_tr` | 720p | 299 | `iptvx_lite:trt-haber-hd` |
| Xəbər | CNN Türk | `CNNTurk.tr` | `dearbulut_tr` | 1080p | 3329 | `iptvx_lite:cnn-turk` |
| Xəbər | NTV | `NTV.tr` | `dearbulut_tr` | 1080p | 7407 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | NTV (Ehtiyat) | `NTV.tr` | `qazim_all` | 1080p | 2068 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | Habertürk | `HaberturkTV.tr` | `dearbulut_tr` | 1080p | 2431 | `iptv_epg_tr:HABERTURK.tr` |
| Xəbər | Haber Global | `HaberGlobal.tr` | `rideordie16_tr` | 720p | 629 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Haber Global (Ehtiyat) | `HaberGlobal.tr` | `dearbulut_tr` | 720p | 1924 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Halk TV | `HalkTV.tr` | `rideordie16_tr` | 1080p | 2917 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | Halk TV (Ehtiyat) | `HalkTV.tr` | `dearbulut_tr` | 1080p | 6745 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | TGRT Haber | `TGRTHaber.tr` | `dearbulut_tr` | 720p | 3182 | `iptv_epg_tr:TGRTHaber.tr` |
| Xəbər | 24 TV | `24TV.tr` | `dearbulut_tr` | 1080p | 2352 | `iptv_epg_tr:KANAL24.tr` |
| Xəbər | Bloomberg HT | `BloombergHT.tr` | `dearbulut_tr` | 1080p | 3136 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | Bloomberg HT (Ehtiyat) | `BloombergHT.tr` | `iptv_org_tr` | 720p | 6274 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | TRT World | `TRTWorld.tr` | `free_tv_tr` | 1080p | 4099 | `iptv_epg_tr:TRTWorld.tr` |
| Xəbər | AS TV | `ASTV.tr` | `dearbulut_tr` | 1080p | 5775 | - |
| Xəbər | DHA | `DHA.tr` | `dearbulut_tr` | 720p | 3382 | - |
| Xəbər | Finans Turk TV | `FinansTurkTV.tr` | `dearbulut_tr` | 720p | 832 | - |
| Xəbər | Flash Haber TV | `FlashHaberTV.tr` | `dearbulut_tr` | 1080p | 8087 | - |
| Xəbər | Haber61 TV | `Haber61TV.tr` | `dearbulut_tr` | 720p | 6219 | - |
| Xəbər | Life TV | `LifeTV.tr` | `dearbulut_tr` | 1080p | 5170 | - |
| Xəbər | OlayTurk TV | `OlayTurkTV.tr` | `dearbulut_tr` | 1080p | 5319 | - |
| Xəbər | TurkHaber TV | `TurkHaberTV.tr` | `dearbulut_tr` | 1080p | 3151 | - |
| Uşaq və Sənədli | Cartoon Network | `CartoonNetwork.tr` | `dearbulut_tr` | 1080p | 1057 | `iptvx_lite:cartoon-network` |
| Uşaq və Sənədli | Spacetoon Türkiye | `SpacetoonTurkey.tr` | `dearbulut_tr` | 720p | 5657 | - |
| Uşaq və Sənədli | BabyTV Turkiye | `BabyTV.uk` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | Disney Jr. | `DisneyJr.tr` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | Minika Cocuk | `MinikaCocuk.tr` | `dearbulut_tr` | 720p | 8507 | `iptvx_lite:minikacocuk-tr` |
| Uşaq və Sənədli | TRT Diyanet Cocuk | `TRTDiyanetCocuk.tr` | `dearbulut_tr` | 720p | 7644 | - |
| Musiqi və Mədəniyyət | Mədəniyyət TV | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | Mədəniyyət TV (Ehtiyat) | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | TRT Müzik | `TRTMuzik.tr` | `rideordie16_tr` | 720p | 340 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | TRT Müzik (Ehtiyat) | `TRTMuzik.tr` | `free_tv_tr` | 720p | 5473 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | Dream Turk | `DreamTurk.tr` | `dearbulut_tr` | 240p | 8248 | - |
| Musiqi və Mədəniyyət | Kral Pop TV | `KralPopTV.tr` | `dearbulut_tr` | 720p | 6221 | - |
| Musiqi və Mədəniyyət | Luys TV | `LuysTV.tr` | `dearbulut_tr` | 1080p | 8246 | - |
| Musiqi və Mədəniyyət | Med Muzik | `MedMuzik.tr` | `dearbulut_tr` | 1080p | 1193 | - |
| Musiqi və Mədəniyyət | Number 1 Ask | `Number1Ask.tr` | `dearbulut_tr` | 720p | 3168 | - |
| Musiqi və Mədəniyyət | Number 1 Damar | `Number1Damar.tr` | `dearbulut_tr` | 720p | 3316 | - |
| Musiqi və Mədəniyyət | Number 1 Dance | `Number1Dance.tr` | `dearbulut_tr` | 720p | 3535 | - |
| Musiqi və Mədəniyyət | Number 1 TV | `Number1TV.tr` | `dearbulut_tr` | 720p | 3223 | - |
| Musiqi və Mədəniyyət | Power Dance | `PowerDance.tr` | `dearbulut_tr` | 1080p | 5099 | - |
| Musiqi və Mədəniyyət | Power Love | `PowerLove.tr` | `dearbulut_tr` | 1080p | 4841 | - |
| Musiqi və Mədəniyyət | PowerTurk Akustik | `PowerTurkAkustik.tr` | `dearbulut_tr` | 1080p | 4275 | - |
| Musiqi və Mədəniyyət | PowerTurk Slow | `PowerTurkSlow.tr` | `dearbulut_tr` | 1080p | 4896 | - |
| Musiqi və Mədəniyyət | PowerTurk Taptaze | `PowerTurkTaptaze.tr` | `dearbulut_tr` | 1080p | 5036 | - |
| Musiqi və Mədəniyyət | Radyo Gunes | `RadyoGunes.tr` | `dearbulut_tr` | 360p | 2365 | - |
| Digər | 4U TV | `4UTV.tr` | `dearbulut_tr` | 720p | 2043 | - |
| Digər | Afroturk TV | `AfroturkTV.tr` | `dearbulut_tr` | 1080p | 2752 | - |
| Digər | Agro TV | `AgroTV.tr` | `dearbulut_tr` | 360p | 7858 | - |
| Digər | Aksu TV | `AksuTV.tr` | `dearbulut_tr` | 720p | 6458 | - |
| Digər | Al Zahra TV Turkish | `AlZahraTVTurkish.tr` | `dearbulut_tr` | 720p | 3656 | - |
| Digər | Altas TV | `AltasTV.tr` | `dearbulut_tr` | 720p | 3073 | - |
| Digər | Anadolu Net TV | `AnadoluNetTV.tr` | `dearbulut_tr` | 1080p | 6150 | - |
| Digər | ATV Alanya | `ATVAlanya.tr` | `dearbulut_tr` | 1080p | 4707 | - |
| Digər | BBC First Turkiye | `BBCFirst.uk` | `iptv_org_tr` | 1080p | 1114 | - |
| Digər | Benguturk TV | `BenguturkTV.tr` | `dearbulut_tr` | 720p | 3383 | - |
| Digər | Bi Kanal | `BiKanal.tr` | `dearbulut_tr` | 1080p | 6616 | - |
| Digər | Bric ve Satranc TV | `BricveSatrancTV.tr` | `dearbulut_tr` | 480p | 913 | - |
| Digər | BRTV | `BRTV.tr` | `dearbulut_tr` | 720p | 5786 | - |
| Digər | Cay TV | `CayTV.tr` | `dearbulut_tr` | 720p | 2672 | - |
| Digər | Ciftci TV | `CiftciTV.tr` | `dearbulut_tr` | 720p | 4985 | - |
| Digər | Cine 1 | `Cine1.tr` | `dearbulut_tr` | 1080p | 3224 | - |
| Digər | Cine 5 TV | `Cine5TV.tr` | `dearbulut_tr` | 720p | 2863 | - |
| Digər | Deniz Postasi TV | `DenizPostasiTV.tr` | `dearbulut_tr` | 720p | 5321 | - |
| Digər | Diyanet TV | `DiyanetTV.tr` | `dearbulut_tr` | 1080p | 7795 | - |
| Digər | Diyar TV | `DiyarTV.tr` | `dearbulut_tr` | 720p | 4340 | - |
| Digər | Dost TV | `DostTV.tr` | `dearbulut_tr` | 576p | 2647 | - |
| Digər | Edessa TV | `EdessaTV.tr` | `dearbulut_tr` | 1080p | 2344 | - |
| Digər | Elsharq TV | `ElsharqTV.tr` | `dearbulut_tr` | 720p | 2382 | - |
| Digər | ERTV | `ERTV.tr` | `dearbulut_tr` | 1080p | 5166 | - |
| Digər | ES TV | `ESTV.tr` | `dearbulut_tr` | 720p | 4793 | - |
| Digər | ETV Kayseri | `ETVKayseri.tr` | `dearbulut_tr` | 720p | 4996 | - |
| Digər | ETV Manisa | `ETVManisa.tr` | `dearbulut_tr` | 1080p | 2901 | - |
| Digər | Fortuna TV | `FortunaTV.tr` | `dearbulut_tr` | 1080p | 3084 | - |
| Digər | FX | `FX.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:fox` |
| Digər | Grand Cinema | `GrandCinema.tr` | `dearbulut_tr` | 720p | 1874 | - |
| Digər | Hunat TV | `HunatTV.tr` | `dearbulut_tr` | 720p | 5245 | - |
| Digər | Icel TV | `IcelTV.tr` | `dearbulut_tr` | 1080p | 2964 | - |
| Digər | Ilke TV | `IlkeTV.tr` | `dearbulut_tr` | 1080p | 2300 | - |
| Digər | Kanal 12 | `Kanal12.tr` | `dearbulut_tr` | 720p | 4958 | - |
| Digər | Kanal 15 | `Kanal15.tr` | `dearbulut_tr` | 720p | 5357 | - |
| Digər | Kanal 23 | `Kanal23.tr` | `dearbulut_tr` | 480p | 5283 | - |
| Digər | Kanal 26 | `Kanal26.tr` | `dearbulut_tr` | 720p | 4682 | - |
| Digər | Kanal 32 | `Kanal32.tr` | `dearbulut_tr` | 720p | 2878 | - |
| Digər | Kanal 58 | `Kanal58.tr` | `dearbulut_tr` | 720p | 4921 | - |
| Digər | Kanal 7 Avrupa | `Kanal7Avrupa.tr` | `dearbulut_tr` | 1080p | 2810 | - |
| Digər | Kanal D Drama | `KanalDDrama.tr` | `dearbulut_tr` | 480p | 3230 | - |
| Digər | Kanal Firat | `KanalFirat.tr` | `dearbulut_tr` | 720p | 5632 | - |
| Digər | Kanal V | `KanalV.tr` | `dearbulut_tr` | 720p | 4985 | - |
| Digər | Kay TV | `KayTV.tr` | `dearbulut_tr` | 720p | 5488 | - |
| Digər | Kayi TV | `KayiTV.tr` | `dearbulut_tr` | 1080p | 3423 | - |
| Digər | Kent Turk | `KentTurk.tr` | `dearbulut_tr` | 1080p | 5500 | - |
| Digər | Kocaeli TV | `KocaeliTV.tr` | `dearbulut_tr` | 1080p | 3205 | - |
| Digər | Konya Olay TV | `KonyaOlayTV.tr` | `dearbulut_tr` | 720p | 5166 | - |
| Digər | Koza TV | `KozaTV.tr` | `dearbulut_tr` | 1080p | 3847 | - |
| Digər | Lalegul TV | `LalegulTV.tr` | `dearbulut_tr` | 720p | 4736 | - |
| Digər | Line TV | `LineTV.tr` | `dearbulut_tr` | 720p | 2934 | `epgshare_tr1:LINETV.tr` |
| Digər | MaviKaradeniz TV | `MaviKaradenizTV.tr` | `dearbulut_tr` | 720p | 5768 | - |
| Digər | Mercan TV | `MercanTV.tr` | `dearbulut_tr` | 576p | 5067 | - |
| Digər | Moj TV | `MojTV.tr` | `dearbulut_tr` | 720p | 2171 | - |
| Digər | MTurk TV | `MTurkTV.tr` | `dearbulut_tr` | 720p | 3100 | - |
| Digər | OBB TV | `OBBTV.tr` | `dearbulut_tr` | 1080p | 7822 | - |
| Digər | On4 TV | `On4TV.tr` | `dearbulut_tr` | 720p | 5678 | - |
| Digər | Pati TV | `PatiTV.tr` | `dearbulut_tr` | 1080p | 2564 | - |
| Digər | Persiana Turkiye | `PersianaTurkiye.fr` | `iptv_org_tr` | 720p | 1933 | - |
| Digər | Power TV | `PowerTV.tr` | `dearbulut_tr` | 1080p | 9135 | - |
| Digər | PowerTurk TV | `PowerTurkTV.tr` | `dearbulut_tr` | 1080p | 6353 | - |
| Digər | RTG int. | `RTGint.ru` | `iptv_org_tr` | 576p | 5977 | `iptvx_lite:rtg-int` |
| Digər | Saban TV | `SabanTV.tr` | `dearbulut_tr` | 720p | 1630 | - |
| Digər | Sat 7 Turk | `Sat7Turk.cy` | `iptv_org_tr` | 720p | 5006 | - |
| Digər | Semerkand TV | `SemerkandTV.tr` | `dearbulut_tr` | 1080p | 7907 | - |
| Digər | Sercem TV | `SercemTV.tr` | `dearbulut_tr` | 1080p | 2263 | - |
| Digər | Sun RTV | `SunRTV.tr` | `dearbulut_tr` | 720p | 4727 | - |
| Digər | TBMM TV | `TBMMTV.tr` | `dearbulut_tr` | 720p | 4417 | - |
| Digər | Tempo TV | `TempoTV.tr` | `dearbulut_tr` | 720p | 4712 | - |
| Digər | Thaqalayn TV | `ThaqalaynTV.tr` | `dearbulut_tr` | 480p | 3108 | - |
| Digər | Tivi 6 | `Tivi6.tr` | `dearbulut_tr` | 720p | 4535 | - |
| Digər | Ton TV | `TonTV.tr` | `dearbulut_tr` | 1080p | 5956 | - |
| Digər | Trabzon Buyuksehir Belediyesi TV | `TrabzonBuyuksehirBelediyesiTV.tr` | `dearbulut_tr` | 1080p | 2542 | - |
| Digər | TRT Arabi | `TRTArabi.tr` | `free_tv_tr` | 1440p | 8208 | - |
| Digər | TRT EBA Ortaokul | `extra-trtebaortaokul.tr` | `free_tv_tr` | 720p | 1848 | - |
| Digər | TRT Genc | `TRTGenc.tr` | `dearbulut_tr` | 360p | 8335 | - |
| Digər | TRT Kurdî | `TRTKurdi.tr` | `free_tv_tr` | 720p | 7914 | - |
| Digər | TV 1 | `TV1.tr` | `dearbulut_tr` | 720p | 2955 | - |
| Digər | TV 264 | `TV264.tr` | `dearbulut_tr` | 1080p | 8050 | - |
| Digər | TV 4 | `TV4.tr` | `dearbulut_tr` | 1080p | 1943 | `iptvx_lite:tv4-ternopil` |
| Digər | TV 41 | `TV41.tr` | `dearbulut_tr` | 720p | 5499 | - |
| Digər | TV 42 | `TV42.tr` | `dearbulut_tr` | 480p | 3186 | - |
| Digər | TV 52 | `TV52.tr` | `dearbulut_tr` | 720p | 3125 | - |
| Digər | TV Den | `TVDen.tr` | `dearbulut_tr` | 468p | 2761 | - |
| Digər | Urfa Natik TV | `UrfaNatikTV.tr` | `dearbulut_tr` | 1080p | 5854 | - |
| Digər | Van 65 TV | `Van65TV.tr` | `dearbulut_tr` | 720p | 5281 | - |
| Digər | YOL TV | `YOLTV.de` | `iptv_org_tr` | 720p | 2448 | - |
| Digər | Zarok TV | `ZarokTV.tr` | `dearbulut_tr` | 1080p | 2741 | - |
