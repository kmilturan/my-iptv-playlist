# IPTV Yayın Listesi Durum Raporu

- **Son Güncelleme:** 2027-01-01 07:23 UTC
- **Çalışma Modu:** `ci`
- **Benzersiz Kanal:** 177
- **Toplam Kayıt (Yedekli):** 210
- **Taranan / Elenen:** 693 ham → 293 aday test → 81 çalışmayan elendi
- **EPG Kapsamı:** 48/177 kanal (**%27.1**)
- **EPG Program Sayısı:** 4681 (`epg.xml.gz`, 484.2 KB)

## Hızlı Bağlantılar

| Dosya | Açıklama | Raw URL |
|---|---|---|
| `playlist.m3u` | Ana liste (Yedekli) | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist.m3u` |
| `playlist_clean.m3u` | Sade liste (Her kanaldan 1 en iyi yayın) | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/playlist_clean.m3u` |
| `epg.xml.gz` | Sıkıştırılmış XMLTV EPG | `https://raw.githubusercontent.com/kmilturan/my-iptv-playlist/main/epg.xml.gz` |

## Gruplara Göre Dağılım

| Grup | Kayıt Sayısı |
|---|---:|
| Azərbaycan | 24 |
| Türkiyə | 30 |
| İdman | 12 |
| Xəbər | 29 |
| Uşaq və Sənədli | 9 |
| Musiqi və Mədəniyyət | 18 |
| Digər | 88 |

## Kalite Dağılımı (Benzersiz Kanallar)

| Kalite | Kanal Sayısı |
|---|---:|
| 720p | 75 |
| Geo-Korumalı | 20 |
| 1080p+ | 69 |
| SD (<720p) | 13 |

## Kanal Detayları

| Grup | Kanal | TVG-ID | Kaynak | Çözünürlük | Gecikme (ms) | EPG |
|---|---|---|---|---:|---:|---|
| Azərbaycan | AzTV | `AzTV.az` | `iptv_org_az` | 720p | 1249 | `iptvx_lite:aztv` |
| Azərbaycan | AzTV (Ehtiyat) | `AzTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:aztv` |
| Azərbaycan | İctimai TV | `IctimaiTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:ictimai-tv` |
| Azərbaycan | ATV Azərbaycan | `AzadTV.az` | `dearbulut_az` | 1080p | 4218 | - |
| Azərbaycan | Xəzər TV | `XezerTV.az` | `custom_1` | 1080p | 1003 | `iptvx_lite:xezer` |
| Azərbaycan | Xəzər TV (Ehtiyat) | `XezerTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:xezer` |
| Azərbaycan | ARB TV | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | ARB TV (Ehtiyat) | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Space TV | `SpaceTV.az` | `iptv_org_az` | 1080p | 1022 | - |
| Azərbaycan | Baku TV | `BakuTV.az` | `custom_1` | 1080p | 1143 | - |
| Azərbaycan | Baku TV (Ehtiyat) | `BakuTV.az` | `free_tv_az` | 720p | 3178 | - |
| Azərbaycan | APA TV | `APATV.az` | `custom_1` | 1080p | 4162 | - |
| Azərbaycan | Kanal S | `KanalS.az` | `free_tv_az` | 1080p | 4559 | - |
| Azərbaycan | Kəpəz TV | `KapazTV.az` | `iptv_org_az` | 540p | 1490 | - |
| Azərbaycan | EL TV | `ELTV.az` | `iptv_org_az` | 360p | 5830 | - |
| Azərbaycan | Dünya TV | `DunyaTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Ayaz TV | `AyazTV.az` | `custom_1` | 1080p | 2609 | - |
| Azərbaycan | Ayaz TV (Ehtiyat) | `AyazTV.az` | `qazim_all` | 720p | 3094 | - |
| Azərbaycan | Azstar TV | `AzstarTV.az` | `free_tv_az` | 1080p | 939 | - |
| Azərbaycan | Azstar TV (Ehtiyat) | `AzstarTV.az` | `custom_1` | 1080p | 1100 | - |
| Azərbaycan | Vilayət TV | `VilayetTV.az` | `iptv_org_az` | 720p | 2512 | - |
| Azərbaycan | Az Star TV | `AzStarTV.ca` | `dearbulut_az` | 1080p | 1061 | - |
| Azərbaycan | Ses TV | `SesTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Show Plus TV | `ShowPlusTV.az` | `iptv_org_az` | 1080p | 931 | - |
| Türkiyə | TRT 1 | `TRT1.tr` | `rideordie16_tr` | 720p | 1797 | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | TRT 1 (Ehtiyat) | `TRT1.tr` | `qazim_all` | 720p | 7121 | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | ATV | `ATV.tr` | `dearbulut_tr` | 1080p | 3376 | `iptvx_lite:atv-hd-tr` |
| Türkiyə | Kanal D | `KanalD.tr` | `qazim_all` | 1080p | 2122 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Kanal D (Ehtiyat) | `KanalD.tr` | `dearbulut_tr` | 1080p | 7554 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Show TV | `ShowTV.tr` | `qazim_all` | 1080p | 2248 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Show TV (Ehtiyat) | `ShowTV.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Star TV | `StarTV.tr` | `dearbulut_tr` | 720p | 1858 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | Star TV (Ehtiyat) | `StarTV.tr` | `qazim_all` | 720p | 5183 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | NOW TV | `NOWTV.tr` | `iptv_org_tr` | 720p | 6031 | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | NOW TV (Ehtiyat) | `NOWTV.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | TV8 | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | TV8 (Ehtiyat) | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | Beyaz TV | `BeyazTV.tr` | `dearbulut_tr` | 1080p | 7447 | `iptv_epg_tr:BEYAZTV.tr` |
| Türkiyə | A2 | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | A2 (Ehtiyat) | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | Teve2 | `Teve2.tr` | `custom_1` | 720p | 1125 | `iptv_epg_tr:Teve2.tr` |
| Türkiyə | TLC | `TLC.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TLC.tr` |
| Türkiyə | DMAX | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | DMAX (Ehtiyat) | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | 360 TV | `360.tr` | `dearbulut_tr` | 1080p | 3247 | `iptv_epg_tr:360.tr` |
| Türkiyə | TRT 2 | `TRT2.tr` | `rideordie16_tr` | 720p | 1863 | `iptv_epg_tr:TRT2.tr` |
| Türkiyə | TRT 2 (Ehtiyat) | `TRT2.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRT2.tr` |
| Türkiyə | TRT Türk | `TRTTurk.tr` | `rideordie16_tr` | 720p | 500 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Türk (Ehtiyat) | `TRTTurk.tr` | `free_tv_tr` | 360p | 5379 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Avaz | `TRTAvaz.tr` | `rideordie16_tr` | 720p | 671 | `iptvx_lite:trt-avaz` |
| Türkiyə | TRT Avaz (Ehtiyat) | `TRTAvaz.tr` | `free_tv_tr` | 720p | 7374 | `iptvx_lite:trt-avaz` |
| Türkiyə | ATV Avrupa | `ATVAvrupa.tr` | `custom_1` | 576p | 1490 | - |
| Türkiyə | Euro D | `EuroD.tr` | `custom_1` | 720p | 954 | - |
| Türkiyə | Euro D (Ehtiyat) | `EuroD.tr` | `qazim_all` | 240p | 7526 | - |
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
| İdman | HT Spor | `HTSpor.tr` | `dearbulut_tr` | 1080p | 8094 | `iptv_epg_tr:HTSPOR.tr` |
| İdman | FB TV | `FBTV.tr` | `rideordie16_tr` | 720p | 4518 | `iptv_epg_tr:FBTV.tr` |
| Xəbər | ARB 24 | `ARB24.az` | `dearbulut_az` | 1080p | 987 | - |
| Xəbər | ARB 24 (Ehtiyat) | `ARB24.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | CBC | `CBC.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:cbc-az` |
| Xəbər | Real TV | `RealTV.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | AnewZ TV | `AnewZTV.az` | `custom_1` | 1080p | 3137 | - |
| Xəbər | TRT Haber | `TRTHaber.tr` | `free_tv_tr` | 720p | 5304 | `iptvx_lite:trt-haber-hd` |
| Xəbər | TRT Haber (Ehtiyat) | `TRTHaber.tr` | `rideordie16_tr` | 720p | 456 | `iptvx_lite:trt-haber-hd` |
| Xəbər | CNN Türk | `CNNTurk.tr` | `dearbulut_tr` | 1080p | 3515 | `iptvx_lite:cnn-turk` |
| Xəbər | NTV | `NTV.tr` | `dearbulut_tr` | 1080p | 7048 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | NTV (Ehtiyat) | `NTV.tr` | `qazim_all` | 1080p | 3564 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | Habertürk | `HaberturkTV.tr` | `dearbulut_tr` | 1080p | 2448 | `iptv_epg_tr:HABERTURK.tr` |
| Xəbər | Haber Global | `HaberGlobal.tr` | `dearbulut_tr` | 720p | 1958 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Haber Global (Ehtiyat) | `HaberGlobal.tr` | `rideordie16_tr` | 720p | 934 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Halk TV | `HalkTV.tr` | `rideordie16_tr` | 1080p | 2393 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | Halk TV (Ehtiyat) | `HalkTV.tr` | `dearbulut_tr` | 1080p | 7002 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | TGRT Haber | `TGRTHaber.tr` | `dearbulut_tr` | 720p | 5049 | `iptv_epg_tr:TGRTHaber.tr` |
| Xəbər | 24 TV | `24TV.tr` | `dearbulut_tr` | 1080p | 2631 | `iptv_epg_tr:KANAL24.tr` |
| Xəbər | Bloomberg HT | `BloombergHT.tr` | `dearbulut_tr` | 1080p | 2626 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | Bloomberg HT (Ehtiyat) | `BloombergHT.tr` | `iptv_org_tr` | 720p | 6032 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | TRT World | `TRTWorld.tr` | `free_tv_tr` | 1080p | 3370 | `iptv_epg_tr:TRTWorld.tr` |
| Xəbər | AS TV | `ASTV.tr` | `dearbulut_tr` | 1080p | 6940 | - |
| Xəbər | DHA | `DHA.tr` | `dearbulut_tr` | 720p | 3555 | - |
| Xəbər | Ekoturk | `Ekoturk.tr` | `dearbulut_tr` | 720p | 8190 | `epgshare_tr1:EKOTÜRK.tr` |
| Xəbər | Finans Turk TV | `FinansTurkTV.tr` | `dearbulut_tr` | 720p | 1066 | - |
| Xəbər | Flash Haber TV | `FlashHaberTV.tr` | `dearbulut_tr` | 1080p | 8382 | - |
| Xəbər | Haber61 TV | `Haber61TV.tr` | `dearbulut_tr` | 720p | 6733 | - |
| Xəbər | Life TV | `LifeTV.tr` | `dearbulut_tr` | 1080p | 4729 | - |
| Xəbər | OlayTurk TV | `OlayTurkTV.tr` | `dearbulut_tr` | 1080p | 4179 | - |
| Xəbər | TurkHaber TV | `TurkHaberTV.tr` | `dearbulut_tr` | 1080p | 3058 | - |
| Uşaq və Sənədli | TRT Çocuk | `TRTCocuk.tr` | `free_tv_tr` | 720p | 3008 | `iptvx_lite:trt-cocuk-tr` |
| Uşaq və Sənədli | TRT Çocuk (Ehtiyat) | `TRTCocuk.tr` | `rideordie16_tr` | 720p | 1546 | `iptvx_lite:trt-cocuk-tr` |
| Uşaq və Sənədli | Cartoon Network | `CartoonNetwork.tr` | `dearbulut_tr` | 1080p | 1273 | `iptvx_lite:cartoon-network` |
| Uşaq və Sənədli | Spacetoon Türkiye | `SpacetoonTurkey.tr` | `dearbulut_tr` | 720p | 4749 | - |
| Uşaq və Sənədli | BabyTV Turkiye | `BabyTV.uk` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | Disney Jr. | `DisneyJr.tr` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | Minika Cocuk | `MinikaCocuk.tr` | `dearbulut_tr` | 720p | 7874 | `iptvx_lite:minikacocuk-tr` |
| Uşaq və Sənədli | Minika Go | `MinikaGo.tr` | `dearbulut_tr` | 720p | 7728 | `epgshare_tr1:MİNİKA.GO.tr` |
| Uşaq və Sənədli | TRT Diyanet Cocuk | `TRTDiyanetCocuk.tr` | `dearbulut_tr` | 720p | 6876 | - |
| Musiqi və Mədəniyyət | Mədəniyyət TV | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | Mədəniyyət TV (Ehtiyat) | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | TRT Müzik | `TRTMuzik.tr` | `rideordie16_tr` | 720p | 386 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | TRT Müzik (Ehtiyat) | `TRTMuzik.tr` | `free_tv_tr` | 720p | 6326 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | Dream Turk | `DreamTurk.tr` | `dearbulut_tr` | 240p | 9011 | - |
| Musiqi və Mədəniyyət | Kral Pop TV | `KralPopTV.tr` | `dearbulut_tr` | 720p | 5813 | - |
| Musiqi və Mədəniyyət | Luys TV | `LuysTV.tr` | `dearbulut_tr` | 1080p | 7465 | - |
| Musiqi və Mədəniyyət | Med Muzik | `MedMuzik.tr` | `dearbulut_tr` | 1080p | 1178 | - |
| Musiqi və Mədəniyyət | Number 1 Ask | `Number1Ask.tr` | `dearbulut_tr` | 720p | 2898 | - |
| Musiqi və Mədəniyyət | Number 1 Damar | `Number1Damar.tr` | `dearbulut_tr` | 720p | 3172 | - |
| Musiqi və Mədəniyyət | Number 1 Dance | `Number1Dance.tr` | `dearbulut_tr` | 720p | 3129 | - |
| Musiqi və Mədəniyyət | Number 1 TV | `Number1TV.tr` | `dearbulut_tr` | 720p | 3159 | - |
| Musiqi və Mədəniyyət | Power Dance | `PowerDance.tr` | `dearbulut_tr` | 1080p | 4837 | - |
| Musiqi və Mədəniyyət | Power Love | `PowerLove.tr` | `dearbulut_tr` | 1080p | 4271 | - |
| Musiqi və Mədəniyyət | PowerTurk Akustik | `PowerTurkAkustik.tr` | `dearbulut_tr` | 1080p | 4844 | - |
| Musiqi və Mədəniyyət | PowerTurk Slow | `PowerTurkSlow.tr` | `dearbulut_tr` | 1080p | 4176 | - |
| Musiqi və Mədəniyyət | PowerTurk Taptaze | `PowerTurkTaptaze.tr` | `dearbulut_tr` | 1080p | 4356 | - |
| Musiqi və Mədəniyyət | Radyo Gunes | `RadyoGunes.tr` | `dearbulut_tr` | 360p | 2476 | - |
| Digər | 4U TV | `4UTV.tr` | `dearbulut_tr` | 720p | 2234 | - |
| Digər | Afroturk TV | `AfroturkTV.tr` | `dearbulut_tr` | 1080p | 3153 | - |
| Digər | Agro TV | `AgroTV.tr` | `dearbulut_tr` | 360p | 8841 | - |
| Digər | Aksu TV | `AksuTV.tr` | `dearbulut_tr` | 720p | 6404 | - |
| Digər | Al Zahra TV Turkish | `AlZahraTVTurkish.tr` | `dearbulut_tr` | 720p | 3966 | - |
| Digər | Altas TV | `AltasTV.tr` | `dearbulut_tr` | 720p | 3012 | - |
| Digər | Anadolu Net TV | `AnadoluNetTV.tr` | `dearbulut_tr` | 1080p | 7001 | - |
| Digər | ATV Alanya | `ATVAlanya.tr` | `dearbulut_tr` | 720p | 4840 | - |
| Digər | BBC First Turkiye | `BBCFirst.uk` | `iptv_org_tr` | 1080p | 1165 | - |
| Digər | Benguturk TV | `BenguturkTV.tr` | `dearbulut_tr` | 720p | 2650 | - |
| Digər | Bi Kanal | `BiKanal.tr` | `dearbulut_tr` | 1080p | 6579 | - |
| Digər | Bric ve Satranc TV | `BricveSatrancTV.tr` | `dearbulut_tr` | 480p | 919 | - |
| Digər | BRTV | `BRTV.tr` | `dearbulut_tr` | 720p | 4927 | - |
| Digər | Cay TV | `CayTV.tr` | `dearbulut_tr` | 720p | 3023 | - |
| Digər | Ciftci TV | `CiftciTV.tr` | `dearbulut_tr` | 720p | 5193 | - |
| Digər | Cine 1 | `Cine1.tr` | `dearbulut_tr` | 1080p | 3870 | - |
| Digər | Cine 5 TV | `Cine5TV.tr` | `dearbulut_tr` | 720p | 3324 | - |
| Digər | Deniz Postasi TV | `DenizPostasiTV.tr` | `dearbulut_tr` | 720p | 5642 | - |
| Digər | Diyanet TV | `DiyanetTV.tr` | `dearbulut_tr` | 1080p | 8415 | - |
| Digər | Diyar TV | `DiyarTV.tr` | `dearbulut_tr` | 720p | 4530 | - |
| Digər | Dost TV | `DostTV.tr` | `dearbulut_tr` | 576p | 2788 | - |
| Digər | Edessa TV | `EdessaTV.tr` | `dearbulut_tr` | 1080p | 2558 | - |
| Digər | ERTV | `ERTV.tr` | `dearbulut_tr` | 1080p | 6129 | - |
| Digər | ES TV | `ESTV.tr` | `dearbulut_tr` | 720p | 6044 | - |
| Digər | ETV Kayseri | `ETVKayseri.tr` | `dearbulut_tr` | 720p | 6100 | - |
| Digər | ETV Manisa | `ETVManisa.tr` | `dearbulut_tr` | 1080p | 3042 | - |
| Digər | Fortuna TV | `FortunaTV.tr` | `dearbulut_tr` | 1080p | 3186 | - |
| Digər | FX | `FX.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:fox` |
| Digər | Grand Cinema | `GrandCinema.tr` | `dearbulut_tr` | 720p | 2109 | - |
| Digər | Hunat TV | `HunatTV.tr` | `dearbulut_tr` | 720p | 4331 | - |
| Digər | Icel TV | `IcelTV.tr` | `dearbulut_tr` | 1080p | 3134 | - |
| Digər | Ilke TV | `IlkeTV.tr` | `dearbulut_tr` | 1080p | 2709 | - |
| Digər | Kanal 12 | `Kanal12.tr` | `dearbulut_tr` | 720p | 4515 | - |
| Digər | Kanal 15 | `Kanal15.tr` | `dearbulut_tr` | 720p | 5868 | - |
| Digər | Kanal 23 | `Kanal23.tr` | `dearbulut_tr` | 480p | 5848 | - |
| Digər | Kanal 26 | `Kanal26.tr` | `dearbulut_tr` | 720p | 5720 | - |
| Digər | Kanal 32 | `Kanal32.tr` | `dearbulut_tr` | 720p | 2934 | - |
| Digər | Kanal 58 | `Kanal58.tr` | `dearbulut_tr` | 720p | 5444 | - |
| Digər | Kanal 7 Avrupa | `Kanal7Avrupa.tr` | `dearbulut_tr` | 1080p | 2916 | - |
| Digər | Kanal D Drama | `KanalDDrama.tr` | `dearbulut_tr` | 480p | 3820 | - |
| Digər | Kanal Firat | `KanalFirat.tr` | `dearbulut_tr` | 720p | 5274 | - |
| Digər | Kanal V | `KanalV.tr` | `dearbulut_tr` | 720p | 5141 | - |
| Digər | Kay TV | `KayTV.tr` | `dearbulut_tr` | 720p | 5241 | - |
| Digər | Kayi TV | `KayiTV.tr` | `dearbulut_tr` | 1080p | 3446 | - |
| Digər | Kent Turk | `KentTurk.tr` | `dearbulut_tr` | 1080p | 4788 | - |
| Digər | Kocaeli TV | `KocaeliTV.tr` | `dearbulut_tr` | 1080p | 3193 | - |
| Digər | Konya Olay TV | `KonyaOlayTV.tr` | `dearbulut_tr` | 720p | 6361 | - |
| Digər | Koza TV | `KozaTV.tr` | `dearbulut_tr` | 1080p | 3377 | - |
| Digər | Lalegul TV | `LalegulTV.tr` | `dearbulut_tr` | 720p | 5269 | - |
| Digər | Line TV | `LineTV.tr` | `dearbulut_tr` | 720p | 3180 | `epgshare_tr1:LINETV.tr` |
| Digər | MaviKaradeniz TV | `MaviKaradenizTV.tr` | `dearbulut_tr` | 720p | 4511 | - |
| Digər | Meltem TV | `MeltemTV.tr` | `dearbulut_tr` | 720p | 4502 | - |
| Digər | Moj TV | `MojTV.tr` | `dearbulut_tr` | 720p | 1985 | - |
| Digər | MTurk TV | `MTurkTV.tr` | `dearbulut_tr` | 720p | 3095 | - |
| Digər | OBB TV | `OBBTV.tr` | `dearbulut_tr` | 1080p | 8209 | - |
| Digər | On4 TV | `On4TV.tr` | `dearbulut_tr` | 720p | 4123 | - |
| Digər | Pati TV | `PatiTV.tr` | `dearbulut_tr` | 1080p | 2917 | - |
| Digər | Persiana Turkiye | `PersianaTurkiye.fr` | `iptv_org_tr` | 720p | 2649 | - |
| Digər | Power TV | `PowerTV.tr` | `dearbulut_tr` | 1080p | 4533 | - |
| Digər | Power TV (Turkiye) (Ehtiyat) | `PowerTV.tr` | `iptv_org_tr` | 1080p | 9976 | - |
| Digər | PowerTurk TV | `PowerTurkTV.tr` | `iptv_org_tr` | 1080p | 4596 | - |
| Digər | PowerTurk TV (Ehtiyat) | `PowerTurkTV.tr` | `dearbulut_tr` | 1080p | 9819 | - |
| Digər | Saban TV | `SabanTV.tr` | `dearbulut_tr` | 720p | 1788 | - |
| Digər | Sat 7 Turk | `Sat7Turk.cy` | `iptv_org_tr` | 720p | 4289 | - |
| Digər | Semerkand TV | `SemerkandTV.tr` | `dearbulut_tr` | 1080p | 7260 | - |
| Digər | Sercem TV | `SercemTV.tr` | `dearbulut_tr` | 1080p | 3156 | - |
| Digər | Sun RTV | `SunRTV.tr` | `dearbulut_tr` | 720p | 4867 | - |
| Digər | TBMM TV | `TBMMTV.tr` | `dearbulut_tr` | 720p | 4760 | - |
| Digər | Tempo TV | `TempoTV.tr` | `dearbulut_tr` | 720p | 4811 | - |
| Digər | Tivi 6 | `Tivi6.tr` | `dearbulut_tr` | 720p | 4022 | - |
| Digər | Ton TV | `TonTV.tr` | `dearbulut_tr` | 1080p | 4724 | - |
| Digər | Trabzon Buyuksehir Belediyesi TV | `TrabzonBuyuksehirBelediyesiTV.tr` | `dearbulut_tr` | 1920p | 2740 | - |
| Digər | TRT Arabi | `TRTArabi.tr` | `free_tv_tr` | 1080p | 5803 | - |
| Digər | TRT EBA Ortaokul | `extra-trtebaortaokul.tr` | `free_tv_tr` | 720p | 1826 | - |
| Digər | TRT Genc | `TRTGenc.tr` | `dearbulut_tr` | 360p | 9572 | - |
| Digər | TRT Kurdî | `TRTKurdi.tr` | `free_tv_tr` | 720p | 8683 | - |
| Digər | TV 1 | `TV1.tr` | `dearbulut_tr` | 720p | 3077 | - |
| Digər | TV 264 | `TV264.tr` | `dearbulut_tr` | 1080p | 6773 | - |
| Digər | TV 4 | `TV4.tr` | `dearbulut_tr` | 1080p | 2857 | `iptvx_lite:tv4-ternopil` |
| Digər | TV 41 | `TV41.tr` | `dearbulut_tr` | 720p | 4201 | - |
| Digər | TV 42 | `TV42.tr` | `dearbulut_tr` | 480p | 3677 | - |
| Digər | TV 52 | `TV52.tr` | `dearbulut_tr` | 720p | 2923 | - |
| Digər | TV Den | `TVDen.tr` | `dearbulut_tr` | 468p | 3111 | - |
| Digər | Urfa Natik TV | `UrfaNatikTV.tr` | `dearbulut_tr` | 1080p | 4424 | - |
| Digər | Van 65 TV | `Van65TV.tr` | `dearbulut_tr` | 720p | 4304 | - |
| Digər | Vav TV | `VavTV.tr` | `dearbulut_tr` | 1080p | 8381 | - |
| Digər | YOL TV | `YOLTV.de` | `iptv_org_tr` | 720p | 2652 | - |
| Digər | Zarok TV | `ZarokTV.tr` | `dearbulut_tr` | 1080p | 3116 | - |
