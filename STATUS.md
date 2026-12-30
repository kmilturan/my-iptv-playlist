# IPTV Yayın Listesi Durum Raporu

- **Son Güncelleme:** 2026-12-30 21:08 UTC
- **Çalışma Modu:** `ci`
- **Benzersiz Kanal:** 175
- **Toplam Kayıt (Yedekli):** 205
- **Taranan / Elenen:** 693 ham → 290 aday test → 79 çalışmayan elendi
- **EPG Kapsamı:** 48/175 kanal (**%27.4**)
- **EPG Program Sayısı:** 4290 (`epg.xml.gz`, 439.3 KB)

## Hızlı Bağlantılar

| Dosya | Açıklama | Raw URL |
|---|---|---|
| `playlist.m3u` | Ana liste (Yedekli) | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist.m3u` |
| `playlist_clean.m3u` | Sade liste (Her kanaldan 1 en iyi yayın) | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist_clean.m3u` |
| `epg.xml.gz` | Sıkıştırılmış XMLTV EPG | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/epg.xml.gz` |

## Gruplara Göre Dağılım

| Grup | Kayıt Sayısı |
|---|---:|
| Azərbaycan | 21 |
| Türkiyə | 29 |
| İdman | 12 |
| Xəbər | 29 |
| Uşaq və Sənədli | 8 |
| Musiqi və Mədəniyyət | 18 |
| Digər | 88 |

## Kalite Dağılımı (Benzersiz Kanallar)

| Kalite | Kanal Sayısı |
|---|---:|
| 720p | 73 |
| Geo-Korumalı | 23 |
| 1080p+ | 68 |
| SD (<720p) | 11 |

## Kanal Detayları

| Grup | Kanal | TVG-ID | Kaynak | Çözünürlük | Gecikme (ms) | EPG |
|---|---|---|---|---:|---:|---|
| Azərbaycan | AzTV | `AzTV.az` | `iptv_org_az` | 720p | 1485 | `iptvx_lite:aztv` |
| Azərbaycan | AzTV (Ehtiyat) | `AzTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:aztv` |
| Azərbaycan | İctimai TV | `IctimaiTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:ictimai-tv` |
| Azərbaycan | ATV Azərbaycan | `AzadTV.az` | `dearbulut_az` | 1080p | 4364 | - |
| Azərbaycan | Xəzər TV | `XezerTV.az` | `custom_1` | 1080p | 1354 | `iptvx_lite:xezer` |
| Azərbaycan | Xəzər TV (Ehtiyat) | `XezerTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:xezer` |
| Azərbaycan | ARB TV | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | ARB TV (Ehtiyat) | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Space TV | `SpaceTV.az` | `iptv_org_az` | 1080p | 1345 | - |
| Azərbaycan | Baku TV | `BakuTV.az` | `free_tv_az` | 1080p | 4053 | - |
| Azərbaycan | APA TV | `APATV.az` | `custom_1` | 1080p | 4168 | - |
| Azərbaycan | Kanal S | `KanalS.az` | `free_tv_az` | 1080p | 4976 | - |
| Azərbaycan | Kəpəz TV | `KapazTV.az` | `iptv_org_az` | 540p | 1572 | - |
| Azərbaycan | Dünya TV | `DunyaTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Ayaz TV | `AyazTV.az` | `custom_1` | 1080p | 3033 | - |
| Azərbaycan | Ayaz TV (Ehtiyat) | `AyazTV.az` | `qazim_all` | 720p | 3135 | - |
| Azərbaycan | Azstar TV | `AzstarTV.az` | `free_tv_az` | 1080p | 816 | - |
| Azərbaycan | Azstar TV (Ehtiyat) | `AzstarTV.az` | `custom_1` | 1080p | 1001 | - |
| Azərbaycan | Vilayət TV | `VilayetTV.az` | `iptv_org_az` | 720p | 2606 | - |
| Azərbaycan | Ses TV | `SesTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Show Plus TV | `ShowPlusTV.az` | `iptv_org_az` | 1080p | 770 | - |
| Türkiyə | TRT 1 | `TRT1.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | TRT 1 (Ehtiyat) | `TRT1.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | ATV | `ATV.tr` | `iptv_org_tr` | 1080p | 5544 | `iptvx_lite:atv-hd-tr` |
| Türkiyə | ATV (Ehtiyat) | `ATV.tr` | `dearbulut_tr` | 360p | 1389 | `iptvx_lite:atv-hd-tr` |
| Türkiyə | Kanal D | `KanalD.tr` | `qazim_all` | 1080p | 1976 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Kanal D (Ehtiyat) | `KanalD.tr` | `dearbulut_tr` | 1080p | 7044 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Show TV | `ShowTV.tr` | `dearbulut_tr` | 1080p | 3133 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Show TV (Ehtiyat) | `ShowTV.tr` | `qazim_all` | 1080p | 2015 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Star TV | `StarTV.tr` | `dearbulut_tr` | 720p | 2252 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | Star TV (Ehtiyat) | `StarTV.tr` | `qazim_all` | 720p | 5874 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | NOW TV | `NOWTV.tr` | `iptv_org_tr` | 720p | 6251 | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | NOW TV (Ehtiyat) | `NOWTV.tr` | `custom_1` | 720p | 7612 | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | TV8 | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | TV8 (Ehtiyat) | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | Beyaz TV | `BeyazTV.tr` | `dearbulut_tr` | 1080p | 7547 | `iptv_epg_tr:BEYAZTV.tr` |
| Türkiyə | A2 | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | A2 (Ehtiyat) | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | Teve2 | `Teve2.tr` | `custom_1` | 720p | 888 | `iptv_epg_tr:Teve2.tr` |
| Türkiyə | TLC | `TLC.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TLC.tr` |
| Türkiyə | DMAX | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | DMAX (Ehtiyat) | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | 360 TV | `360.tr` | `dearbulut_tr` | 1080p | 2957 | `iptv_epg_tr:360.tr` |
| Türkiyə | TRT 2 | `TRT2.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRT2.tr` |
| Türkiyə | TRT Türk | `TRTTurk.tr` | `rideordie16_tr` | 720p | 1296 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Türk (Ehtiyat) | `TRTTurk.tr` | `free_tv_tr` | 360p | 8231 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Avaz | `TRTAvaz.tr` | `rideordie16_tr` | 720p | 1634 | `iptvx_lite:trt-avaz` |
| Türkiyə | TRT Avaz (Ehtiyat) | `TRTAvaz.tr` | `free_tv_tr` | 720p | 7831 | `iptvx_lite:trt-avaz` |
| Türkiyə | Euro D | `EuroD.tr` | `custom_1` | 720p | 1042 | - |
| Türkiyə | Euro D (Ehtiyat) | `EuroD.tr` | `qazim_all` | 240p | 4480 | - |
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
| İdman | HT Spor | `HTSpor.tr` | `dearbulut_tr` | 1080p | 8012 | `iptv_epg_tr:HTSPOR.tr` |
| İdman | FB TV | `FBTV.tr` | `rideordie16_tr` | 720p | 4184 | `iptv_epg_tr:FBTV.tr` |
| Xəbər | ARB 24 | `ARB24.az` | `dearbulut_az` | 1080p | 1392 | - |
| Xəbər | ARB 24 (Ehtiyat) | `ARB24.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | CBC | `CBC.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:cbc-az` |
| Xəbər | Real TV | `RealTV.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | AnewZ TV | `AnewZTV.az` | `custom_1` | 1080p | 3062 | - |
| Xəbər | TRT Haber | `TRTHaber.tr` | `rideordie16_tr` | 720p | 1435 | `iptvx_lite:trt-haber-hd` |
| Xəbər | TRT Haber (Ehtiyat) | `TRTHaber.tr` | `free_tv_tr` | 720p | 7790 | `iptvx_lite:trt-haber-hd` |
| Xəbər | CNN Türk | `CNNTurk.tr` | `dearbulut_tr` | 1080p | 5045 | `iptvx_lite:cnn-turk` |
| Xəbər | NTV | `NTV.tr` | `dearbulut_tr` | 1080p | 7722 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | NTV (Ehtiyat) | `NTV.tr` | `qazim_all` | 1080p | 3320 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | Habertürk | `HaberturkTV.tr` | `dearbulut_tr` | 1080p | 2503 | `iptv_epg_tr:HABERTURK.tr` |
| Xəbər | Haber Global | `HaberGlobal.tr` | `rideordie16_tr` | 720p | 696 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Haber Global (Ehtiyat) | `HaberGlobal.tr` | `dearbulut_tr` | 720p | 2089 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Halk TV | `HalkTV.tr` | `rideordie16_tr` | 1080p | 2192 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | Halk TV (Ehtiyat) | `HalkTV.tr` | `dearbulut_tr` | 1080p | 7265 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | TGRT Haber | `TGRTHaber.tr` | `dearbulut_tr` | 720p | 3626 | `iptv_epg_tr:TGRTHaber.tr` |
| Xəbər | 24 TV | `24TV.tr` | `dearbulut_tr` | 1080p | 1973 | `iptv_epg_tr:KANAL24.tr` |
| Xəbər | Bloomberg HT | `BloombergHT.tr` | `dearbulut_tr` | 1080p | 3080 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | Bloomberg HT (Ehtiyat) | `BloombergHT.tr` | `iptv_org_tr` | 720p | 5411 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | TRT World | `TRTWorld.tr` | `free_tv_tr` | 1080p | 5746 | `iptv_epg_tr:TRTWorld.tr` |
| Xəbər | AS TV | `ASTV.tr` | `dearbulut_tr` | 1080p | 6250 | - |
| Xəbər | DHA | `DHA.tr` | `dearbulut_tr` | 720p | 3634 | - |
| Xəbər | Ekoturk | `Ekoturk.tr` | `dearbulut_tr` | 720p | 8273 | `epgshare_tr1:EKOTÜRK.tr` |
| Xəbər | Finans Turk TV | `FinansTurkTV.tr` | `dearbulut_tr` | 720p | 1024 | - |
| Xəbər | Flash Haber TV | `FlashHaberTV.tr` | `dearbulut_tr` | 1080p | 7952 | - |
| Xəbər | Haber61 TV | `Haber61TV.tr` | `dearbulut_tr` | 720p | 7212 | - |
| Xəbər | Life TV | `LifeTV.tr` | `dearbulut_tr` | 1080p | 4647 | - |
| Xəbər | OlayTurk TV | `OlayTurkTV.tr` | `dearbulut_tr` | 1080p | 4383 | - |
| Xəbər | TurkHaber TV | `TurkHaberTV.tr` | `dearbulut_tr` | 1080p | 3129 | - |
| Uşaq və Sənədli | TRT Çocuk | `TRTCocuk.tr` | `rideordie16_tr` | 720p | 2082 | `iptvx_lite:trt-cocuk-tr` |
| Uşaq və Sənədli | Cartoon Network | `CartoonNetwork.tr` | `dearbulut_tr` | 1080p | 1969 | `iptvx_lite:cartoon-network` |
| Uşaq və Sənədli | Spacetoon Türkiye | `SpacetoonTurkey.tr` | `dearbulut_tr` | 720p | 9581 | - |
| Uşaq və Sənədli | BabyTV Turkiye | `BabyTV.uk` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | Disney Jr. | `DisneyJr.tr` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | Minika Cocuk | `MinikaCocuk.tr` | `dearbulut_tr` | 720p | 8356 | `iptvx_lite:minikacocuk-tr` |
| Uşaq və Sənədli | Minika Go | `MinikaGo.tr` | `dearbulut_tr` | 720p | 7635 | `epgshare_tr1:MİNİKA.GO.tr` |
| Uşaq və Sənədli | TRT Diyanet Cocuk | `TRTDiyanetCocuk.tr` | `dearbulut_tr` | 720p | 8295 | - |
| Musiqi və Mədəniyyət | Mədəniyyət TV | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | Mədəniyyət TV (Ehtiyat) | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | TRT Müzik | `TRTMuzik.tr` | `free_tv_tr` | 720p | 5049 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | TRT Müzik (Ehtiyat) | `TRTMuzik.tr` | `rideordie16_tr` | 720p | 328 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | Dream Turk | `DreamTurk.tr` | `dearbulut_tr` | 240p | 8436 | - |
| Musiqi və Mədəniyyət | Kral Pop TV | `KralPopTV.tr` | `dearbulut_tr` | 720p | 6860 | - |
| Musiqi və Mədəniyyət | Luys TV | `LuysTV.tr` | `dearbulut_tr` | 1080p | 7698 | - |
| Musiqi və Mədəniyyət | Med Muzik | `MedMuzik.tr` | `dearbulut_tr` | 1080p | 1227 | - |
| Musiqi və Mədəniyyət | Number 1 Ask | `Number1Ask.tr` | `dearbulut_tr` | 720p | 3150 | - |
| Musiqi və Mədəniyyət | Number 1 Damar | `Number1Damar.tr` | `dearbulut_tr` | 720p | 3014 | - |
| Musiqi və Mədəniyyət | Number 1 Dance | `Number1Dance.tr` | `dearbulut_tr` | 720p | 3281 | - |
| Musiqi və Mədəniyyət | Number 1 TV | `Number1TV.tr` | `dearbulut_tr` | 720p | 3716 | - |
| Musiqi və Mədəniyyət | Power Dance | `PowerDance.tr` | `dearbulut_tr` | 1080p | 4935 | - |
| Musiqi və Mədəniyyət | Power Love | `PowerLove.tr` | `dearbulut_tr` | 1080p | 5108 | - |
| Musiqi və Mədəniyyət | PowerTurk Akustik | `PowerTurkAkustik.tr` | `dearbulut_tr` | 1080p | 4540 | - |
| Musiqi və Mədəniyyət | PowerTurk Slow | `PowerTurkSlow.tr` | `dearbulut_tr` | 1080p | 4597 | - |
| Musiqi və Mədəniyyət | PowerTurk Taptaze | `PowerTurkTaptaze.tr` | `dearbulut_tr` | 1080p | 5495 | - |
| Musiqi və Mədəniyyət | Radyo Gunes | `RadyoGunes.tr` | `dearbulut_tr` | 360p | 2419 | - |
| Digər | 4U TV | `4UTV.tr` | `dearbulut_tr` | 720p | 2349 | - |
| Digər | Afroturk TV | `AfroturkTV.tr` | `dearbulut_tr` | 1080p | 3151 | - |
| Digər | Agro TV | `AgroTV.tr` | `dearbulut_tr` | 360p | 8729 | - |
| Digər | Aksu TV | `AksuTV.tr` | `dearbulut_tr` | 720p | 6445 | - |
| Digər | Al Zahra TV Turkish | `AlZahraTVTurkish.tr` | `dearbulut_tr` | 720p | 5370 | - |
| Digər | Altas TV | `AltasTV.tr` | `dearbulut_tr` | 720p | 3074 | - |
| Digər | Anadolu Net TV | `AnadoluNetTV.tr` | `dearbulut_tr` | 1080p | 6366 | - |
| Digər | ATV Alanya | `ATVAlanya.tr` | `dearbulut_tr` | 1080p | 4930 | - |
| Digər | BBC First Turkiye | `BBCFirst.uk` | `iptv_org_tr` | 1080p | 1081 | - |
| Digər | Benguturk TV | `BenguturkTV.tr` | `dearbulut_tr` | 720p | 3099 | - |
| Digər | Bi Kanal | `BiKanal.tr` | `dearbulut_tr` | 1080p | 6051 | - |
| Digər | Bric ve Satranc TV | `BricveSatrancTV.tr` | `dearbulut_tr` | 480p | 1005 | - |
| Digər | BRTV | `BRTV.tr` | `dearbulut_tr` | 720p | 5363 | - |
| Digər | Cay TV | `CayTV.tr` | `dearbulut_tr` | 720p | 3050 | - |
| Digər | Ciftci TV | `CiftciTV.tr` | `dearbulut_tr` | 720p | 5883 | - |
| Digər | Cine 1 | `Cine1.tr` | `dearbulut_tr` | 1080p | 3745 | - |
| Digər | Cine 5 TV | `Cine5TV.tr` | `dearbulut_tr` | 720p | 3262 | - |
| Digər | Deniz Postasi TV | `DenizPostasiTV.tr` | `dearbulut_tr` | 720p | 6237 | - |
| Digər | Diyanet TV | `DiyanetTV.tr` | `dearbulut_tr` | 1080p | 8310 | - |
| Digər | Diyar TV | `DiyarTV.tr` | `dearbulut_tr` | 720p | 4977 | - |
| Digər | Dost TV | `DostTV.tr` | `dearbulut_tr` | 576p | 2986 | - |
| Digər | Edessa TV | `EdessaTV.tr` | `dearbulut_tr` | 1080p | 2723 | - |
| Digər | Elsharq TV | `ElsharqTV.tr` | `dearbulut_tr` | 720p | 3004 | - |
| Digər | ERTV | `ERTV.tr` | `dearbulut_tr` | 1080p | 6649 | - |
| Digər | ES TV | `ESTV.tr` | `dearbulut_tr` | 720p | 5745 | - |
| Digər | ETV Kayseri | `ETVKayseri.tr` | `dearbulut_tr` | 720p | 6056 | - |
| Digər | ETV Manisa | `ETVManisa.tr` | `dearbulut_tr` | 1080p | 2965 | - |
| Digər | Fortuna TV | `FortunaTV.tr` | `dearbulut_tr` | 1080p | 3026 | - |
| Digər | FX | `FX.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:fox` |
| Digər | Grand Cinema | `GrandCinema.tr` | `dearbulut_tr` | 720p | 2116 | - |
| Digər | Hunat TV | `HunatTV.tr` | `dearbulut_tr` | 720p | 5392 | - |
| Digər | Icel TV | `IcelTV.tr` | `dearbulut_tr` | 1080p | 3141 | - |
| Digər | Ilke TV | `IlkeTV.tr` | `dearbulut_tr` | 1080p | 2704 | - |
| Digər | Kanal 12 | `Kanal12.tr` | `dearbulut_tr` | 720p | 5589 | - |
| Digər | Kanal 15 | `Kanal15.tr` | `dearbulut_tr` | 720p | 6139 | - |
| Digər | Kanal 23 | `Kanal23.tr` | `dearbulut_tr` | 480p | 5615 | - |
| Digər | Kanal 26 | `Kanal26.tr` | `dearbulut_tr` | 720p | 5170 | - |
| Digər | Kanal 32 | `Kanal32.tr` | `dearbulut_tr` | 720p | 3068 | - |
| Digər | Kanal 58 | `Kanal58.tr` | `dearbulut_tr` | 720p | 4670 | - |
| Digər | Kanal 7 Avrupa | `Kanal7Avrupa.tr` | `dearbulut_tr` | 1080p | 2887 | - |
| Digər | Kanal Firat | `KanalFirat.tr` | `dearbulut_tr` | 720p | 4559 | - |
| Digər | Kanal V | `KanalV.tr` | `dearbulut_tr` | 720p | 5398 | - |
| Digər | Kay TV | `KayTV.tr` | `dearbulut_tr` | 720p | 5632 | - |
| Digər | Kayi TV | `KayiTV.tr` | `dearbulut_tr` | 1080p | 3117 | - |
| Digər | Kent Turk | `KentTurk.tr` | `dearbulut_tr` | 1080p | 5131 | - |
| Digər | Kocaeli TV | `KocaeliTV.tr` | `dearbulut_tr` | 1080p | 3081 | - |
| Digər | Konya Olay TV | `KonyaOlayTV.tr` | `dearbulut_tr` | 720p | 5728 | - |
| Digər | Koza TV | `KozaTV.tr` | `dearbulut_tr` | 1080p | 3351 | - |
| Digər | Lalegul TV | `LalegulTV.tr` | `dearbulut_tr` | 720p | 5909 | - |
| Digər | Line TV | `LineTV.tr` | `dearbulut_tr` | 720p | 3033 | `epgshare_tr1:LINETV.tr` |
| Digər | MaviKaradeniz TV | `MaviKaradenizTV.tr` | `dearbulut_tr` | 720p | 4541 | - |
| Digər | Meltem TV | `MeltemTV.tr` | `dearbulut_tr` | 720p | 4690 | - |
| Digər | Mercan TV | `MercanTV.tr` | `dearbulut_tr` | 576p | 4417 | - |
| Digər | Moj TV | `MojTV.tr` | `dearbulut_tr` | 720p | 2220 | - |
| Digər | MTurk TV | `MTurkTV.tr` | `dearbulut_tr` | 720p | 2875 | - |
| Digər | OBB TV | `OBBTV.tr` | `dearbulut_tr` | 1080p | 8320 | - |
| Digər | On4 TV | `On4TV.tr` | `dearbulut_tr` | 720p | 4010 | - |
| Digər | Pati TV | `PatiTV.tr` | `dearbulut_tr` | 1080p | 2754 | - |
| Digər | Persiana Turkiye | `PersianaTurkiye.fr` | `iptv_org_tr` | 720p | 2121 | - |
| Digər | Power TV | `PowerTV.tr` | `dearbulut_tr` | 1080p | 4603 | - |
| Digər | Power TV (Turkiye) (Ehtiyat) | `PowerTV.tr` | `iptv_org_tr` | 1080p | 9058 | - |
| Digər | PowerTurk TV | `PowerTurkTV.tr` | `dearbulut_tr` | 1080p | 4801 | - |
| Digər | Saban TV | `SabanTV.tr` | `dearbulut_tr` | 720p | 1973 | - |
| Digər | Sat 7 Turk | `Sat7Turk.cy` | `iptv_org_tr` | 720p | 4131 | - |
| Digər | Sercem TV | `SercemTV.tr` | `dearbulut_tr` | 1080p | 2484 | - |
| Digər | Sun RTV | `SunRTV.tr` | `dearbulut_tr` | 720p | 4186 | - |
| Digər | TBMM TV | `TBMMTV.tr` | `dearbulut_tr` | 720p | 4665 | - |
| Digər | Tempo TV | `TempoTV.tr` | `dearbulut_tr` | 720p | 4247 | - |
| Digər | Thaqalayn TV | `ThaqalaynTV.tr` | `dearbulut_tr` | 480p | 3560 | - |
| Digər | Tivi 6 | `Tivi6.tr` | `dearbulut_tr` | 720p | 4146 | - |
| Digər | Ton TV | `TonTV.tr` | `dearbulut_tr` | 1080p | 4581 | - |
| Digər | Trabzon Buyuksehir Belediyesi TV | `TrabzonBuyuksehirBelediyesiTV.tr` | `dearbulut_tr` | 1080p | 3144 | - |
| Digər | TRT Arabi | `TRTArabi.tr` | `free_tv_tr` | 1080p | 5135 | - |
| Digər | TRT EBA Ortaokul | `extra-trtebaortaokul.tr` | `free_tv_tr` | 720p | 2184 | - |
| Digər | TRT Genc | `TRTGenc.tr` | `ci_geo_preserved` | Geo | - | - |
| Digər | TRT Kurdî | `TRTKurdi.tr` | `free_tv_tr` | 720p | 5657 | - |
| Digər | TV 1 | `TV1.tr` | `dearbulut_tr` | 720p | 3000 | - |
| Digər | TV 264 | `TV264.tr` | `dearbulut_tr` | 1080p | 7604 | - |
| Digər | TV 4 | `TV4.tr` | `dearbulut_tr` | 1080p | 2507 | `iptvx_lite:tv4-ternopil` |
| Digər | TV 41 | `TV41.tr` | `dearbulut_tr` | 720p | 3946 | - |
| Digər | TV 42 | `TV42.tr` | `dearbulut_tr` | 480p | 3540 | - |
| Digər | TV 52 | `TV52.tr` | `dearbulut_tr` | 720p | 3042 | - |
| Digər | TV Den | `TVDen.tr` | `dearbulut_tr` | 468p | 3055 | - |
| Digər | Urfa Natik TV | `UrfaNatikTV.tr` | `dearbulut_tr` | 1080p | 4540 | - |
| Digər | Van 65 TV | `Van65TV.tr` | `dearbulut_tr` | 720p | 4265 | - |
| Digər | Vav TV | `VavTV.tr` | `dearbulut_tr` | 1080p | 8582 | - |
| Digər | YOL TV | `YOLTV.de` | `iptv_org_tr` | 720p | 2690 | - |
| Digər | Zarok TV | `ZarokTV.tr` | `dearbulut_tr` | 1080p | 3307 | - |
