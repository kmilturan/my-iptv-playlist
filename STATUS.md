# IPTV Yayın Listesi Durum Raporu

- **Son Güncelleme:** 2027-01-01 20:12 UTC
- **Çalışma Modu:** `ci`
- **Benzersiz Kanal:** 171
- **Toplam Kayıt (Yedekli):** 201
- **Taranan / Elenen:** 692 ham → 290 aday test → 85 çalışmayan elendi
- **EPG Kapsamı:** 44/171 kanal (**%25.7**)
- **EPG Program Sayısı:** 4052 (`epg.xml.gz`, 454.7 KB)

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
| İdman | 11 |
| Xəbər | 30 |
| Uşaq və Sənədli | 7 |
| Musiqi və Mədəniyyət | 17 |
| Digər | 85 |

## Kalite Dağılımı (Benzersiz Kanallar)

| Kalite | Kanal Sayısı |
|---|---:|
| 1080p+ | 64 |
| Geo-Korumalı | 22 |
| 720p | 74 |
| SD (<720p) | 11 |

## Kanal Detayları

| Grup | Kanal | TVG-ID | Kaynak | Çözünürlük | Gecikme (ms) | EPG |
|---|---|---|---|---:|---:|---|
| Azərbaycan | AzTV | `AzTV.az` | `iptv_org_az` | 1080p | 1320 | `iptvx_lite:aztv` |
| Azərbaycan | AzTV (Ehtiyat) | `AzTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:aztv` |
| Azərbaycan | İctimai TV | `IctimaiTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:ictimai-tv` |
| Azərbaycan | ATV Azərbaycan | `AzadTV.az` | `dearbulut_az` | 1080p | 4638 | - |
| Azərbaycan | Xəzər TV | `XezerTV.az` | `custom_1` | 1080p | 1042 | `iptvx_lite:xezer` |
| Azərbaycan | Xəzər TV (Ehtiyat) | `XezerTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:xezer` |
| Azərbaycan | ARB TV | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | ARB TV (Ehtiyat) | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Space TV | `SpaceTV.az` | `iptv_org_az` | 1080p | 1080 | - |
| Azərbaycan | Baku TV | `BakuTV.az` | `free_tv_az` | 720p | 4076 | - |
| Azərbaycan | APA TV | `APATV.az` | `custom_1` | 1080p | 4798 | - |
| Azərbaycan | Kanal S | `KanalS.az` | `free_tv_az` | 1080p | 5260 | - |
| Azərbaycan | Kəpəz TV | `KapazTV.az` | `iptv_org_az` | 540p | 6687 | - |
| Azərbaycan | EL TV | `ELTV.az` | `iptv_org_az` | 360p | 7220 | - |
| Azərbaycan | Dünya TV | `DunyaTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Ayaz TV | `AyazTV.az` | `custom_1` | 1080p | 433 | - |
| Azərbaycan | Ayaz TV (Ehtiyat) | `AyazTV.az` | `qazim_all` | 720p | 2887 | - |
| Azərbaycan | Azstar TV | `AzstarTV.az` | `free_tv_az` | 1080p | 1456 | - |
| Azərbaycan | Azstar TV (Ehtiyat) | `AzstarTV.az` | `custom_1` | 1080p | 1581 | - |
| Azərbaycan | Vilayət TV | `VilayetTV.az` | `iptv_org_az` | 720p | 3176 | - |
| Azərbaycan | Ses TV | `SesTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Show Plus TV | `ShowPlusTV.az` | `iptv_org_az` | 1080p | 1274 | - |
| Türkiyə | TRT 1 | `TRT1.tr` | `rideordie16_tr` | 720p | 1788 | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | TRT 1 (Ehtiyat) | `TRT1.tr` | `qazim_all` | 720p | 2989 | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | ATV | `ATV.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:atv-hd-tr` |
| Türkiyə | Kanal D | `KanalD.tr` | `qazim_all` | 1080p | 2453 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Kanal D (Ehtiyat) | `KanalD.tr` | `dearbulut_tr` | 1080p | 9081 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Show TV | `ShowTV.tr` | `qazim_all` | 1080p | 2336 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Show TV (Ehtiyat) | `ShowTV.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Star TV | `StarTV.tr` | `dearbulut_tr` | 720p | 2484 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | Star TV (Ehtiyat) | `StarTV.tr` | `qazim_all` | 720p | 6580 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | NOW TV | `NOWTV.tr` | `iptv_org_tr` | 720p | 7174 | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | NOW TV (Ehtiyat) | `NOWTV.tr` | `custom_1` | 720p | 6112 | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | TV8 | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | TV8 (Ehtiyat) | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | Beyaz TV | `BeyazTV.tr` | `dearbulut_tr` | 1080p | 8647 | `iptv_epg_tr:BEYAZTV.tr` |
| Türkiyə | A2 | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | A2 (Ehtiyat) | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | Teve2 | `Teve2.tr` | `custom_1` | 720p | 1310 | `iptv_epg_tr:Teve2.tr` |
| Türkiyə | TLC | `TLC.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TLC.tr` |
| Türkiyə | DMAX | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | DMAX (Ehtiyat) | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | 360 TV | `360.tr` | `dearbulut_tr` | 1080p | 3678 | `iptv_epg_tr:360.tr` |
| Türkiyə | TRT 2 | `TRT2.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRT2.tr` |
| Türkiyə | TRT Türk | `TRTTurk.tr` | `free_tv_tr` | 1440p | 3091 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Türk (Ehtiyat) | `TRTTurk.tr` | `rideordie16_tr` | 720p | 1303 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Avaz | `TRTAvaz.tr` | `free_tv_tr` | 720p | 4770 | `iptvx_lite:trt-avaz` |
| Türkiyə | TRT Avaz (Ehtiyat) | `TRTAvaz.tr` | `rideordie16_tr` | 720p | 1940 | `iptvx_lite:trt-avaz` |
| Türkiyə | ATV Avrupa | `ATVAvrupa.tr` | `custom_1` | 576p | 2200 | - |
| Türkiyə | Euro D | `EuroD.tr` | `custom_1` | 720p | 1156 | - |
| Türkiyə | Euro D (Ehtiyat) | `EuroD.tr` | `qazim_all` | 240p | 6286 | - |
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
| İdman | FB TV | `FBTV.tr` | `rideordie16_tr` | 720p | 5238 | `iptv_epg_tr:FBTV.tr` |
| Xəbər | ARB 24 | `ARB24.az` | `dearbulut_az` | 1080p | 1079 | - |
| Xəbər | ARB 24 (Ehtiyat) | `ARB24.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | CBC | `CBC.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:cbc-az` |
| Xəbər | Real TV | `RealTV.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | AnewZ TV | `AnewZTV.az` | `custom_1` | 1080p | 3664 | - |
| Xəbər | TRT Haber | `TRTHaber.tr` | `free_tv_tr` | 720p | 2081 | `iptvx_lite:trt-haber-hd` |
| Xəbər | TRT Haber (Ehtiyat) | `TRTHaber.tr` | `rideordie16_tr` | 720p | 139 | `iptvx_lite:trt-haber-hd` |
| Xəbər | CNN Türk | `CNNTurk.tr` | `dearbulut_tr` | 1080p | 4829 | `iptvx_lite:cnn-turk` |
| Xəbər | NTV | `NTV.tr` | `qazim_all` | 1080p | 3784 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | NTV (Ehtiyat) | `NTV.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:ntv-hd-tr` |
| Xəbər | Habertürk | `HaberturkTV.tr` | `dearbulut_tr` | 1080p | 3328 | `iptv_epg_tr:HABERTURK.tr` |
| Xəbər | Haber Global | `HaberGlobal.tr` | `rideordie16_tr` | 720p | 958 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Haber Global (Ehtiyat) | `HaberGlobal.tr` | `dearbulut_tr` | 720p | 2872 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Halk TV | `HalkTV.tr` | `rideordie16_tr` | 1080p | 2700 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | Halk TV (Ehtiyat) | `HalkTV.tr` | `dearbulut_tr` | 1080p | 8982 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | TGRT Haber | `TGRTHaber.tr` | `dearbulut_tr` | 720p | 7505 | `iptv_epg_tr:TGRTHaber.tr` |
| Xəbər | 24 TV | `24TV.tr` | `dearbulut_tr` | 1080p | 4031 | `iptv_epg_tr:KANAL24.tr` |
| Xəbər | Bloomberg HT | `BloombergHT.tr` | `dearbulut_tr` | 1080p | 4568 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | Bloomberg HT (Ehtiyat) | `BloombergHT.tr` | `iptv_org_tr` | 720p | 7231 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | TRT World | `TRTWorld.tr` | `free_tv_tr` | 1080p | 4240 | `iptv_epg_tr:TRTWorld.tr` |
| Xəbər | TRT World (Ehtiyat) | `TRTWorld.tr` | `dearbulut_tr` | 1080p | 9724 | `iptv_epg_tr:TRTWorld.tr` |
| Xəbər | AS TV | `ASTV.tr` | `dearbulut_tr` | 1080p | 6003 | - |
| Xəbər | DHA | `DHA.tr` | `dearbulut_tr` | 720p | 4395 | - |
| Xəbər | Finans Turk TV | `FinansTurkTV.tr` | `dearbulut_tr` | 720p | 1585 | - |
| Xəbər | Flash Haber TV | `FlashHaberTV.tr` | `dearbulut_tr` | 1080p | 9404 | - |
| Xəbər | Guneydogu TV | `GuneydoguTV.tr` | `dearbulut_tr` | 720p | 3774 | - |
| Xəbər | Haber61 TV | `Haber61TV.tr` | `dearbulut_tr` | 720p | 7862 | - |
| Xəbər | Life TV | `LifeTV.tr` | `dearbulut_tr` | 1080p | 5289 | - |
| Xəbər | OlayTurk TV | `OlayTurkTV.tr` | `dearbulut_tr` | 1080p | 4944 | - |
| Xəbər | TurkHaber TV | `TurkHaberTV.tr` | `dearbulut_tr` | 1080p | 3882 | - |
| Uşaq və Sənədli | TRT Çocuk | `TRTCocuk.tr` | `free_tv_tr` | 720p | 5486 | `iptvx_lite:trt-cocuk-tr` |
| Uşaq və Sənədli | TRT Çocuk (Ehtiyat) | `TRTCocuk.tr` | `rideordie16_tr` | 720p | 1706 | `iptvx_lite:trt-cocuk-tr` |
| Uşaq və Sənədli | Cartoon Network | `CartoonNetwork.tr` | `iptv_org_tr` | 720p | 2813 | `iptvx_lite:cartoon-network` |
| Uşaq və Sənədli | Spacetoon Türkiye | `SpacetoonTurkey.tr` | `dearbulut_tr` | 720p | 5820 | - |
| Uşaq və Sənədli | BabyTV Turkiye | `BabyTV.uk` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | Disney Jr. | `DisneyJr.tr` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | TRT Diyanet Cocuk | `TRTDiyanetCocuk.tr` | `dearbulut_tr` | 720p | 6710 | - |
| Musiqi və Mədəniyyət | Mədəniyyət TV | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | Mədəniyyət TV (Ehtiyat) | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | TRT Müzik | `TRTMuzik.tr` | `free_tv_tr` | 720p | 3733 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | TRT Müzik (Ehtiyat) | `TRTMuzik.tr` | `rideordie16_tr` | 720p | 341 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | Kral Pop TV | `KralPopTV.tr` | `dearbulut_tr` | 720p | 7899 | - |
| Musiqi və Mədəniyyət | Luys TV | `LuysTV.tr` | `dearbulut_tr` | 1080p | 8334 | - |
| Musiqi və Mədəniyyət | Med Muzik | `MedMuzik.tr` | `dearbulut_tr` | 1080p | 1576 | - |
| Musiqi və Mədəniyyət | Number 1 Ask | `Number1Ask.tr` | `dearbulut_tr` | 720p | 3585 | - |
| Musiqi və Mədəniyyət | Number 1 Damar | `Number1Damar.tr` | `dearbulut_tr` | 720p | 3256 | - |
| Musiqi və Mədəniyyət | Number 1 Dance | `Number1Dance.tr` | `dearbulut_tr` | 720p | 4276 | - |
| Musiqi və Mədəniyyət | Number 1 TV | `Number1TV.tr` | `dearbulut_tr` | 720p | 3635 | - |
| Musiqi və Mədəniyyət | Power Dance | `PowerDance.tr` | `dearbulut_tr` | 1080p | 6733 | - |
| Musiqi və Mədəniyyət | Power Love | `PowerLove.tr` | `dearbulut_tr` | 1080p | 6364 | - |
| Musiqi və Mədəniyyət | PowerTurk Akustik | `PowerTurkAkustik.tr` | `dearbulut_tr` | 1080p | 5891 | - |
| Musiqi və Mədəniyyət | PowerTurk Slow | `PowerTurkSlow.tr` | `dearbulut_tr` | 1080p | 5703 | - |
| Musiqi və Mədəniyyət | PowerTurk Taptaze | `PowerTurkTaptaze.tr` | `dearbulut_tr` | 1080p | 6569 | - |
| Musiqi və Mədəniyyət | Radyo Gunes | `RadyoGunes.tr` | `dearbulut_tr` | 360p | 3065 | - |
| Digər | 4U TV | `4UTV.tr` | `dearbulut_tr` | 720p | 2565 | - |
| Digər | Afroturk TV | `AfroturkTV.tr` | `dearbulut_tr` | 1080p | 3953 | - |
| Digər | Aksu TV | `AksuTV.tr` | `dearbulut_tr` | 720p | 6193 | - |
| Digər | Al Zahra TV Turkish | `AlZahraTVTurkish.tr` | `dearbulut_tr` | 720p | 5837 | - |
| Digər | Altas TV | `AltasTV.tr` | `dearbulut_tr` | 720p | 3932 | - |
| Digər | Anadolu Net TV | `AnadoluNetTV.tr` | `dearbulut_tr` | 1080p | 6140 | - |
| Digər | Aras TV | `ArasTV.tr` | `dearbulut_tr` | 720p | 1788 | - |
| Digər | ATV Alanya | `ATVAlanya.tr` | `dearbulut_tr` | 720p | 6294 | - |
| Digər | BBC First Turkiye | `BBCFirst.uk` | `iptv_org_tr` | 1080p | 1477 | - |
| Digər | Benguturk TV | `BenguturkTV.tr` | `dearbulut_tr` | 720p | 3956 | - |
| Digər | Bi Kanal | `BiKanal.tr` | `dearbulut_tr` | 1080p | 7887 | - |
| Digər | Bric ve Satranc TV | `BricveSatrancTV.tr` | `dearbulut_tr` | 480p | 1203 | - |
| Digər | BRTV | `BRTV.tr` | `dearbulut_tr` | 720p | 5528 | - |
| Digər | Cay TV | `CayTV.tr` | `dearbulut_tr` | 720p | 3806 | - |
| Digər | Ciftci TV | `CiftciTV.tr` | `dearbulut_tr` | 720p | 5105 | - |
| Digər | Cine 1 | `Cine1.tr` | `dearbulut_tr` | 1080p | 5924 | - |
| Digər | Cine 5 TV | `Cine5TV.tr` | `dearbulut_tr` | 720p | 4040 | - |
| Digər | Deniz Postasi TV | `DenizPostasiTV.tr` | `dearbulut_tr` | 720p | 5157 | - |
| Digər | Diyanet TV | `DiyanetTV.tr` | `dearbulut_tr` | 1080p | 9500 | - |
| Digər | Diyar TV | `DiyarTV.tr` | `dearbulut_tr` | 720p | 5416 | - |
| Digər | Dost TV | `DostTV.tr` | `dearbulut_tr` | 576p | 3480 | - |
| Digər | Edessa TV | `EdessaTV.tr` | `dearbulut_tr` | 1080p | 3340 | - |
| Digər | Elsharq TV | `ElsharqTV.tr` | `dearbulut_tr` | 720p | 3493 | - |
| Digər | ERTV | `ERTV.tr` | `dearbulut_tr` | 1080p | 5597 | - |
| Digər | ES TV | `ESTV.tr` | `dearbulut_tr` | 720p | 5454 | - |
| Digər | ETV Kayseri | `ETVKayseri.tr` | `dearbulut_tr` | 720p | 5795 | - |
| Digər | ETV Manisa | `ETVManisa.tr` | `dearbulut_tr` | 1080p | 3839 | - |
| Digər | Fortuna TV | `FortunaTV.tr` | `dearbulut_tr` | 1080p | 3927 | - |
| Digər | FX | `FX.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:fox` |
| Digər | Grand Cinema | `GrandCinema.tr` | `dearbulut_tr` | 720p | 2512 | - |
| Digər | Hunat TV | `HunatTV.tr` | `dearbulut_tr` | 720p | 5213 | - |
| Digər | Icel TV | `IcelTV.tr` | `dearbulut_tr` | 1080p | 3793 | - |
| Digər | Ilke TV | `IlkeTV.tr` | `dearbulut_tr` | 1080p | 2907 | - |
| Digər | Kanal 12 | `Kanal12.tr` | `dearbulut_tr` | 720p | 4911 | - |
| Digər | Kanal 15 | `Kanal15.tr` | `dearbulut_tr` | 720p | 5301 | - |
| Digər | Kanal 23 | `Kanal23.tr` | `dearbulut_tr` | 480p | 6190 | - |
| Digər | Kanal 26 | `Kanal26.tr` | `dearbulut_tr` | 720p | 4722 | - |
| Digər | Kanal 32 | `Kanal32.tr` | `dearbulut_tr` | 720p | 3752 | - |
| Digər | Kanal 58 | `Kanal58.tr` | `dearbulut_tr` | 720p | 5281 | - |
| Digər | Kanal 7 Avrupa | `Kanal7Avrupa.tr` | `dearbulut_tr` | 1080p | 3508 | - |
| Digər | Kanal D Drama | `KanalDDrama.tr` | `dearbulut_tr` | 480p | 6182 | - |
| Digər | Kanal Firat | `KanalFirat.tr` | `dearbulut_tr` | 720p | 5201 | - |
| Digər | Kanal V | `KanalV.tr` | `dearbulut_tr` | 720p | 4810 | - |
| Digər | Kay TV | `KayTV.tr` | `dearbulut_tr` | 720p | 5429 | - |
| Digər | Kayi TV | `KayiTV.tr` | `dearbulut_tr` | 1080p | 4097 | - |
| Digər | Kent Turk | `KentTurk.tr` | `dearbulut_tr` | 1080p | 4974 | - |
| Digər | Kocaeli TV | `KocaeliTV.tr` | `dearbulut_tr` | 1080p | 3919 | - |
| Digər | Konya Olay TV | `KonyaOlayTV.tr` | `dearbulut_tr` | 720p | 5258 | - |
| Digər | Koza TV | `KozaTV.tr` | `dearbulut_tr` | 1080p | 4057 | - |
| Digər | Lalegul TV | `LalegulTV.tr` | `dearbulut_tr` | 720p | 7209 | - |
| Digər | Line TV | `LineTV.tr` | `dearbulut_tr` | 720p | 3892 | `epgshare_tr1:LINETV.tr` |
| Digər | MaviKaradeniz TV | `MaviKaradenizTV.tr` | `dearbulut_tr` | 720p | 5102 | - |
| Digər | Meltem TV | `MeltemTV.tr` | `dearbulut_tr` | 720p | 5548 | - |
| Digər | Moj TV | `MojTV.tr` | `dearbulut_tr` | 720p | 2879 | - |
| Digər | MTurk TV | `MTurkTV.tr` | `dearbulut_tr` | 720p | 3799 | - |
| Digər | On4 TV | `On4TV.tr` | `dearbulut_tr` | 720p | 4755 | - |
| Digər | Pati TV | `PatiTV.tr` | `dearbulut_tr` | 1080p | 3390 | - |
| Digər | Persiana Turkiye | `PersianaTurkiye.fr` | `iptv_org_tr` | 720p | 2594 | - |
| Digər | Power TV | `PowerTV.tr` | `dearbulut_tr` | 1080p | 5485 | - |
| Digər | PowerTurk TV | `PowerTurkTV.tr` | `dearbulut_tr` | 1080p | 5457 | - |
| Digər | Saban TV | `SabanTV.tr` | `dearbulut_tr` | 720p | 2803 | - |
| Digər | Sat 7 Turk | `Sat7Turk.cy` | `iptv_org_tr` | 720p | 5104 | - |
| Digər | Semerkand TV | `SemerkandTV.tr` | `dearbulut_tr` | 1080p | 8236 | - |
| Digər | Sercem TV | `SercemTV.tr` | `dearbulut_tr` | 1080p | 2927 | - |
| Digər | Sun RTV | `SunRTV.tr` | `dearbulut_tr` | 720p | 5109 | - |
| Digər | TBMM TV | `TBMMTV.tr` | `dearbulut_tr` | 720p | 5799 | - |
| Digər | Tempo TV | `TempoTV.tr` | `dearbulut_tr` | 720p | 4911 | - |
| Digər | Tivi 6 | `Tivi6.tr` | `dearbulut_tr` | 720p | 5186 | - |
| Digər | Ton TV | `TonTV.tr` | `dearbulut_tr` | 1080p | 5284 | - |
| Digər | Trabzon Buyuksehir Belediyesi TV | `TrabzonBuyuksehirBelediyesiTV.tr` | `dearbulut_tr` | 1080p | 3372 | - |
| Digər | TRT Arabi | `TRTArabi.tr` | `free_tv_tr` | 1080p | 2818 | - |
| Digər | TRT EBA Ortaokul | `extra-trtebaortaokul.tr` | `free_tv_tr` | 720p | 752 | - |
| Digər | TRT Genc | `TRTGenc.tr` | `dearbulut_tr` | 360p | 6167 | - |
| Digər | TRT Kurdî | `TRTKurdi.tr` | `free_tv_tr` | 720p | 5885 | - |
| Digər | TV 1 | `TV1.tr` | `dearbulut_tr` | 720p | 3776 | - |
| Digər | TV 264 | `TV264.tr` | `dearbulut_tr` | 1080p | 7995 | - |
| Digər | TV 4 | `TV4.tr` | `dearbulut_tr` | 1080p | 3516 | `iptvx_lite:tv4-ternopil` |
| Digər | TV 41 | `TV41.tr` | `dearbulut_tr` | 720p | 5133 | - |
| Digər | TV 42 | `TV42.tr` | `dearbulut_tr` | 480p | 3942 | - |
| Digər | TV 52 | `TV52.tr` | `dearbulut_tr` | 720p | 3744 | - |
| Digər | TV Den | `TVDen.tr` | `dearbulut_tr` | 468p | 3575 | - |
| Digər | Urfa Natik TV | `UrfaNatikTV.tr` | `dearbulut_tr` | 1080p | 5078 | - |
| Digər | Van 65 TV | `Van65TV.tr` | `dearbulut_tr` | 720p | 5184 | - |
| Digər | YOL TV | `YOLTV.de` | `iptv_org_tr` | 720p | 3086 | - |
| Digər | Zarok TV | `ZarokTV.tr` | `dearbulut_tr` | 1080p | 3766 | - |
