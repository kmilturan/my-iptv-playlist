# IPTV Yayın Listesi Durum Raporu

- **Son Güncelleme:** 2026-12-31 20:03 UTC
- **Çalışma Modu:** `ci`
- **Benzersiz Kanal:** 173
- **Toplam Kayıt (Yedekli):** 206
- **Taranan / Elenen:** 692 ham → 291 aday test → 83 çalışmayan elendi
- **EPG Kapsamı:** 48/173 kanal (**%27.7**)
- **EPG Program Sayısı:** 4499 (`epg.xml.gz`, 464.1 KB)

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
| Xəbər | 29 |
| Uşaq və Sənədli | 9 |
| Musiqi və Mədəniyyət | 18 |
| Digər | 87 |

## Kalite Dağılımı (Benzersiz Kanallar)

| Kalite | Kanal Sayısı |
|---|---:|
| 720p | 75 |
| Geo-Korumalı | 21 |
| 1080p+ | 65 |
| SD (<720p) | 12 |

## Kanal Detayları

| Grup | Kanal | TVG-ID | Kaynak | Çözünürlük | Gecikme (ms) | EPG |
|---|---|---|---|---:|---:|---|
| Azərbaycan | AzTV | `AzTV.az` | `iptv_org_az` | 720p | 1301 | `iptvx_lite:aztv` |
| Azərbaycan | AzTV (Ehtiyat) | `AzTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:aztv` |
| Azərbaycan | İctimai TV | `IctimaiTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:ictimai-tv` |
| Azərbaycan | ATV Azərbaycan | `AzadTV.az` | `dearbulut_az` | 1080p | 4782 | - |
| Azərbaycan | Xəzər TV | `XezerTV.az` | `custom_1` | 1080p | 1135 | `iptvx_lite:xezer` |
| Azərbaycan | Xəzər TV (Ehtiyat) | `XezerTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:xezer` |
| Azərbaycan | ARB TV | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | ARB TV (Ehtiyat) | `ARB.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Space TV | `SpaceTV.az` | `iptv_org_az` | 1080p | 1154 | - |
| Azərbaycan | Baku TV | `BakuTV.az` | `free_tv_az` | 1080p | 4458 | - |
| Azərbaycan | Baku TV (Ehtiyat) | `BakuTV.az` | `custom_1` | 1080p | 1691 | - |
| Azərbaycan | APA TV | `APATV.az` | `custom_1` | 1080p | 4396 | - |
| Azərbaycan | Kanal S | `KanalS.az` | `free_tv_az` | 1080p | 5226 | - |
| Azərbaycan | Kəpəz TV | `KapazTV.az` | `iptv_org_az` | 540p | 4520 | - |
| Azərbaycan | Dünya TV | `DunyaTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Ayaz TV | `AyazTV.az` | `custom_1` | 1080p | 3088 | - |
| Azərbaycan | Ayaz TV (Ehtiyat) | `AyazTV.az` | `qazim_all` | 720p | 3061 | - |
| Azərbaycan | Azstar TV | `AzstarTV.az` | `free_tv_az` | 1080p | 1135 | - |
| Azərbaycan | Azstar TV (Ehtiyat) | `AzstarTV.az` | `custom_1` | 1080p | 1698 | - |
| Azərbaycan | Vilayət TV | `VilayetTV.az` | `iptv_org_az` | 720p | 2738 | - |
| Azərbaycan | Ses TV | `SesTV.az` | `ci_geo_preserved` | Geo | - | - |
| Azərbaycan | Show Plus TV | `ShowPlusTV.az` | `iptv_org_az` | 1080p | 1300 | - |
| Türkiyə | TRT 1 | `TRT1.tr` | `rideordie16_tr` | 720p | 1412 | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | TRT 1 (Ehtiyat) | `TRT1.tr` | `qazim_all` | 720p | 5614 | `iptv_epg_tr:TRT1.tr` |
| Türkiyə | ATV | `ATV.tr` | `dearbulut_tr` | 360p | 3731 | `iptvx_lite:atv-hd-tr` |
| Türkiyə | ATV (Ehtiyat) | `ATV.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:atv-hd-tr` |
| Türkiyə | Kanal D | `KanalD.tr` | `qazim_all` | 1080p | 2613 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Kanal D (Ehtiyat) | `KanalD.tr` | `dearbulut_tr` | 1080p | 8479 | `iptvx_lite:kanal-d-hd` |
| Türkiyə | Show TV | `ShowTV.tr` | `dearbulut_tr` | 1080p | 3766 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Show TV (Ehtiyat) | `ShowTV.tr` | `qazim_all` | 1080p | 2187 | `iptv_epg_tr:ShowTV.tr` |
| Türkiyə | Star TV | `StarTV.tr` | `dearbulut_tr` | 720p | 2150 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | Star TV (Ehtiyat) | `StarTV.tr` | `qazim_all` | 720p | 5850 | `iptv_epg_tr:StarTV.tr` |
| Türkiyə | NOW TV | `NOWTV.tr` | `custom_1` | 720p | 3478 | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | NOW TV (Ehtiyat) | `NOWTV.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:NOWTV.tr` |
| Türkiyə | TV8 | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | TV8 (Ehtiyat) | `TV8.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TV8.tr` |
| Türkiyə | Beyaz TV | `BeyazTV.tr` | `dearbulut_tr` | 1080p | 7948 | `iptv_epg_tr:BEYAZTV.tr` |
| Türkiyə | A2 | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | A2 (Ehtiyat) | `A2.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:amedia2` |
| Türkiyə | Teve2 | `Teve2.tr` | `custom_1` | 720p | 1164 | `iptv_epg_tr:Teve2.tr` |
| Türkiyə | TLC | `TLC.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TLC.tr` |
| Türkiyə | DMAX | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | DMAX (Ehtiyat) | `DMAX.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:DMAX.tr` |
| Türkiyə | 360 TV | `360.tr` | `dearbulut_tr` | 1080p | 3512 | `iptv_epg_tr:360.tr` |
| Türkiyə | TRT 2 | `TRT2.tr` | `ci_geo_preserved` | Geo | - | `iptv_epg_tr:TRT2.tr` |
| Türkiyə | TRT Türk | `TRTTurk.tr` | `rideordie16_tr` | 720p | 1245 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Türk (Ehtiyat) | `TRTTurk.tr` | `free_tv_tr` | 360p | 5019 | `iptvx_lite:trt-turk-tr` |
| Türkiyə | TRT Avaz | `TRTAvaz.tr` | `rideordie16_tr` | 720p | 1814 | `iptvx_lite:trt-avaz` |
| Türkiyə | TRT Avaz (Ehtiyat) | `TRTAvaz.tr` | `free_tv_tr` | 720p | 8791 | `iptvx_lite:trt-avaz` |
| Türkiyə | Euro D | `EuroD.tr` | `custom_1` | 720p | 1305 | - |
| Türkiyə | Euro D (Ehtiyat) | `EuroD.tr` | `qazim_all` | 240p | 5574 | - |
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
| İdman | HT Spor | `HTSpor.tr` | `dearbulut_tr` | 1080p | 9585 | `iptv_epg_tr:HTSPOR.tr` |
| İdman | FB TV | `FBTV.tr` | `rideordie16_tr` | 720p | 4129 | `iptv_epg_tr:FBTV.tr` |
| Xəbər | ARB 24 | `ARB24.az` | `dearbulut_az` | 1080p | 1161 | - |
| Xəbər | ARB 24 (Ehtiyat) | `ARB24.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | CBC | `CBC.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:cbc-az` |
| Xəbər | Real TV | `RealTV.az` | `ci_geo_preserved` | Geo | - | - |
| Xəbər | AnewZ TV | `AnewZTV.az` | `custom_1` | 1080p | 2060 | - |
| Xəbər | TRT Haber | `TRTHaber.tr` | `free_tv_tr` | 720p | 3885 | `iptvx_lite:trt-haber-hd` |
| Xəbər | TRT Haber (Ehtiyat) | `TRTHaber.tr` | `rideordie16_tr` | 720p | 461 | `iptvx_lite:trt-haber-hd` |
| Xəbər | CNN Türk | `CNNTurk.tr` | `dearbulut_tr` | 1080p | 4414 | `iptvx_lite:cnn-turk` |
| Xəbər | NTV | `NTV.tr` | `dearbulut_tr` | 1080p | 7288 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | NTV (Ehtiyat) | `NTV.tr` | `qazim_all` | 1080p | 4755 | `iptvx_lite:ntv-hd-tr` |
| Xəbər | Habertürk | `HaberturkTV.tr` | `dearbulut_tr` | 1080p | 3520 | `iptv_epg_tr:HABERTURK.tr` |
| Xəbər | Haber Global | `HaberGlobal.tr` | `rideordie16_tr` | 720p | 765 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Haber Global (Ehtiyat) | `HaberGlobal.tr` | `dearbulut_tr` | 720p | 2614 | `iptv_epg_tr:HABERGLOBAL.tr` |
| Xəbər | Halk TV | `HalkTV.tr` | `rideordie16_tr` | 1080p | 3082 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | Halk TV (Ehtiyat) | `HalkTV.tr` | `dearbulut_tr` | 1080p | 7877 | `iptv_epg_tr:HalkTV.tr` |
| Xəbər | TGRT Haber | `TGRTHaber.tr` | `dearbulut_tr` | 720p | 4458 | `iptv_epg_tr:TGRTHaber.tr` |
| Xəbər | 24 TV | `24TV.tr` | `dearbulut_tr` | 1080p | 3540 | `iptv_epg_tr:KANAL24.tr` |
| Xəbər | Bloomberg HT | `BloombergHT.tr` | `dearbulut_tr` | 1080p | 3326 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | Bloomberg HT (Ehtiyat) | `BloombergHT.tr` | `iptv_org_tr` | 720p | 7410 | `iptvx_lite:bloomberg-ht-tr` |
| Xəbər | TRT World | `TRTWorld.tr` | `free_tv_tr` | 1080p | 4327 | `iptv_epg_tr:TRTWorld.tr` |
| Xəbər | AS TV | `ASTV.tr` | `dearbulut_tr` | 1080p | 5336 | - |
| Xəbər | DHA | `DHA.tr` | `dearbulut_tr` | 720p | 4193 | - |
| Xəbər | Ekoturk | `Ekoturk.tr` | `dearbulut_tr` | 720p | 9505 | `epgshare_tr1:EKOTÜRK.tr` |
| Xəbər | Finans Turk TV | `FinansTurkTV.tr` | `dearbulut_tr` | 720p | 1585 | - |
| Xəbər | Flash Haber TV | `FlashHaberTV.tr` | `dearbulut_tr` | 1080p | 8721 | - |
| Xəbər | Haber61 TV | `Haber61TV.tr` | `dearbulut_tr` | 720p | 9282 | - |
| Xəbər | Life TV | `LifeTV.tr` | `dearbulut_tr` | 1080p | 5290 | - |
| Xəbər | OlayTurk TV | `OlayTurkTV.tr` | `dearbulut_tr` | 1080p | 5138 | - |
| Xəbər | TurkHaber TV | `TurkHaberTV.tr` | `dearbulut_tr` | 1080p | 4505 | - |
| Uşaq və Sənədli | TRT Çocuk | `TRTCocuk.tr` | `rideordie16_tr` | 720p | 1630 | `iptvx_lite:trt-cocuk-tr` |
| Uşaq və Sənədli | TRT Çocuk (Ehtiyat) | `TRTCocuk.tr` | `free_tv_tr` | 720p | 7360 | `iptvx_lite:trt-cocuk-tr` |
| Uşaq və Sənədli | Cartoon Network | `CartoonNetwork.tr` | `dearbulut_tr` | 1080p | 1643 | `iptvx_lite:cartoon-network` |
| Uşaq və Sənədli | Spacetoon Türkiye | `SpacetoonTurkey.tr` | `dearbulut_tr` | 720p | 6347 | - |
| Uşaq və Sənədli | BabyTV Turkiye | `BabyTV.uk` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | Disney Jr. | `DisneyJr.tr` | `ci_geo_preserved` | Geo | - | - |
| Uşaq və Sənədli | Minika Cocuk | `MinikaCocuk.tr` | `dearbulut_tr` | 720p | 9322 | `iptvx_lite:minikacocuk-tr` |
| Uşaq və Sənədli | Minika Go | `MinikaGo.tr` | `dearbulut_tr` | 720p | 9274 | `epgshare_tr1:MİNİKA.GO.tr` |
| Uşaq və Sənədli | TRT Diyanet Cocuk | `TRTDiyanetCocuk.tr` | `dearbulut_tr` | 720p | 9081 | - |
| Musiqi və Mədəniyyət | Mədəniyyət TV | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | Mədəniyyət TV (Ehtiyat) | `MedeniyyetTV.az` | `ci_geo_preserved` | Geo | - | `iptvx_lite:medeniyyet` |
| Musiqi və Mədəniyyət | TRT Müzik | `TRTMuzik.tr` | `free_tv_tr` | 720p | 4607 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | TRT Müzik (Ehtiyat) | `TRTMuzik.tr` | `rideordie16_tr` | 720p | 582 | `iptvx_lite:trt-muzik-tr` |
| Musiqi və Mədəniyyət | Dream Turk | `DreamTurk.tr` | `dearbulut_tr` | 240p | 8937 | - |
| Musiqi və Mədəniyyət | Kral Pop TV | `KralPopTV.tr` | `dearbulut_tr` | 720p | 6227 | - |
| Musiqi və Mədəniyyət | Luys TV | `LuysTV.tr` | `dearbulut_tr` | 1080p | 8708 | - |
| Musiqi və Mədəniyyət | Med Muzik | `MedMuzik.tr` | `dearbulut_tr` | 1080p | 1769 | - |
| Musiqi və Mədəniyyət | Number 1 Ask | `Number1Ask.tr` | `dearbulut_tr` | 720p | 3486 | - |
| Musiqi və Mədəniyyət | Number 1 Damar | `Number1Damar.tr` | `dearbulut_tr` | 720p | 3720 | - |
| Musiqi və Mədəniyyət | Number 1 Dance | `Number1Dance.tr` | `dearbulut_tr` | 720p | 3777 | - |
| Musiqi və Mədəniyyət | Number 1 TV | `Number1TV.tr` | `dearbulut_tr` | 720p | 3549 | - |
| Musiqi və Mədəniyyət | Power Dance | `PowerDance.tr` | `dearbulut_tr` | 1080p | 4711 | - |
| Musiqi və Mədəniyyət | Power Love | `PowerLove.tr` | `dearbulut_tr` | 1080p | 4335 | - |
| Musiqi və Mədəniyyət | PowerTurk Akustik | `PowerTurkAkustik.tr` | `dearbulut_tr` | 1080p | 3859 | - |
| Musiqi və Mədəniyyət | PowerTurk Slow | `PowerTurkSlow.tr` | `dearbulut_tr` | 1080p | 4015 | - |
| Musiqi və Mədəniyyət | PowerTurk Taptaze | `PowerTurkTaptaze.tr` | `dearbulut_tr` | 1080p | 3899 | - |
| Musiqi və Mədəniyyət | Radyo Gunes | `RadyoGunes.tr` | `dearbulut_tr` | 360p | 3080 | - |
| Digər | 4U TV | `4UTV.tr` | `dearbulut_tr` | 720p | 2816 | - |
| Digər | Afroturk TV | `AfroturkTV.tr` | `dearbulut_tr` | 1080p | 4646 | - |
| Digər | Aksu TV | `AksuTV.tr` | `dearbulut_tr` | 720p | 5232 | - |
| Digər | Al Zahra TV Turkish | `AlZahraTVTurkish.tr` | `dearbulut_tr` | 720p | 6308 | - |
| Digər | Altas TV | `AltasTV.tr` | `dearbulut_tr` | 720p | 4401 | - |
| Digər | Anadolu Net TV | `AnadoluNetTV.tr` | `dearbulut_tr` | 1080p | 5320 | - |
| Digər | ATV Alanya | `ATVAlanya.tr` | `dearbulut_tr` | 720p | 6015 | - |
| Digər | BBC First Turkiye | `BBCFirst.uk` | `iptv_org_tr` | 1080p | 1640 | - |
| Digər | Benguturk TV | `BenguturkTV.tr` | `dearbulut_tr` | 720p | 4161 | - |
| Digər | Bi Kanal | `BiKanal.tr` | `dearbulut_tr` | 720p | 7996 | - |
| Digər | Bric ve Satranc TV | `BricveSatrancTV.tr` | `dearbulut_tr` | 480p | 1265 | - |
| Digər | BRTV | `BRTV.tr` | `dearbulut_tr` | 720p | 5112 | - |
| Digər | Cay TV | `CayTV.tr` | `dearbulut_tr` | 720p | 4526 | - |
| Digər | Ciftci TV | `CiftciTV.tr` | `dearbulut_tr` | 720p | 5056 | - |
| Digər | Cine 1 | `Cine1.tr` | `dearbulut_tr` | 1080p | 4358 | - |
| Digər | Cine 5 TV | `Cine5TV.tr` | `dearbulut_tr` | 720p | 4610 | - |
| Digər | Deniz Postasi TV | `DenizPostasiTV.tr` | `dearbulut_tr` | 720p | 5362 | - |
| Digər | Diyanet TV | `DiyanetTV.tr` | `dearbulut_tr` | 1080p | 8921 | - |
| Digər | Diyar TV | `DiyarTV.tr` | `dearbulut_tr` | 720p | 4749 | - |
| Digər | Dost TV | `DostTV.tr` | `dearbulut_tr` | 576p | 3406 | - |
| Digər | Edessa TV | `EdessaTV.tr` | `dearbulut_tr` | 1080p | 3199 | - |
| Digər | Elsharq TV | `ElsharqTV.tr` | `dearbulut_tr` | 720p | 4096 | - |
| Digər | ERTV | `ERTV.tr` | `dearbulut_tr` | 1080p | 5072 | - |
| Digər | ES TV | `ESTV.tr` | `dearbulut_tr` | 720p | 4869 | - |
| Digər | ETV Kayseri | `ETVKayseri.tr` | `dearbulut_tr` | 720p | 5229 | - |
| Digər | ETV Manisa | `ETVManisa.tr` | `dearbulut_tr` | 1080p | 4359 | - |
| Digər | Fortuna TV | `FortunaTV.tr` | `dearbulut_tr` | 1080p | 4543 | - |
| Digər | FX | `FX.tr` | `ci_geo_preserved` | Geo | - | `iptvx_lite:fox` |
| Digər | Grand Cinema | `GrandCinema.tr` | `dearbulut_tr` | 720p | 2516 | - |
| Digər | Hunat TV | `HunatTV.tr` | `dearbulut_tr` | 720p | 5201 | - |
| Digər | Icel TV | `IcelTV.tr` | `dearbulut_tr` | 1080p | 4507 | - |
| Digər | Ilke TV | `IlkeTV.tr` | `dearbulut_tr` | 1080p | 3671 | - |
| Digər | Kanal 12 | `Kanal12.tr` | `dearbulut_tr` | 720p | 4989 | - |
| Digər | Kanal 15 | `Kanal15.tr` | `dearbulut_tr` | 720p | 5060 | - |
| Digər | Kanal 23 | `Kanal23.tr` | `dearbulut_tr` | 480p | 7095 | - |
| Digər | Kanal 26 | `Kanal26.tr` | `dearbulut_tr` | 720p | 5141 | - |
| Digər | Kanal 32 | `Kanal32.tr` | `dearbulut_tr` | 720p | 4348 | - |
| Digər | Kanal 58 | `Kanal58.tr` | `dearbulut_tr` | 720p | 5186 | - |
| Digər | Kanal 7 Avrupa | `Kanal7Avrupa.tr` | `dearbulut_tr` | 1080p | 3100 | - |
| Digər | Kanal D Drama | `KanalDDrama.tr` | `dearbulut_tr` | 480p | 2333 | - |
| Digər | Kanal Firat | `KanalFirat.tr` | `dearbulut_tr` | 720p | 5204 | - |
| Digər | Kanal V | `KanalV.tr` | `dearbulut_tr` | 720p | 4951 | - |
| Digər | Kay TV | `KayTV.tr` | `dearbulut_tr` | 720p | 5327 | - |
| Digər | Kayi TV | `KayiTV.tr` | `dearbulut_tr` | 1080p | 3428 | - |
| Digər | Kent Turk | `KentTurk.tr` | `dearbulut_tr` | 1080p | 5180 | - |
| Digər | Kocaeli TV | `KocaeliTV.tr` | `dearbulut_tr` | 1080p | 4708 | - |
| Digər | Konya Olay TV | `KonyaOlayTV.tr` | `dearbulut_tr` | 720p | 5485 | - |
| Digər | Koza TV | `KozaTV.tr` | `dearbulut_tr` | 1080p | 4807 | - |
| Digər | Lalegul TV | `LalegulTV.tr` | `dearbulut_tr` | 720p | 6916 | - |
| Digər | Line TV | `LineTV.tr` | `dearbulut_tr` | 720p | 4359 | `epgshare_tr1:LINETV.tr` |
| Digər | MaviKaradeniz TV | `MaviKaradenizTV.tr` | `dearbulut_tr` | 720p | 4970 | - |
| Digər | Meltem TV | `MeltemTV.tr` | `dearbulut_tr` | 720p | 4805 | - |
| Digər | Mercan TV | `MercanTV.tr` | `dearbulut_tr` | 576p | 5096 | - |
| Digər | Moj TV | `MojTV.tr` | `dearbulut_tr` | 720p | 2961 | - |
| Digər | MTurk TV | `MTurkTV.tr` | `dearbulut_tr` | 720p | 4392 | - |
| Digər | On4 TV | `On4TV.tr` | `dearbulut_tr` | 720p | 4898 | - |
| Digər | Pati TV | `PatiTV.tr` | `dearbulut_tr` | 1080p | 3855 | - |
| Digər | Persiana Turkiye | `PersianaTurkiye.fr` | `iptv_org_tr` | 720p | 2692 | - |
| Digər | Power TV | `PowerTV.tr` | `dearbulut_tr` | 1080p | 5824 | - |
| Digər | Power TV (Turkiye) (Ehtiyat) | `PowerTV.tr` | `iptv_org_tr` | 1080p | 9723 | - |
| Digər | PowerTurk TV | `PowerTurkTV.tr` | `iptv_org_tr` | 1080p | 5687 | - |
| Digər | PowerTurk TV (Ehtiyat) | `PowerTurkTV.tr` | `dearbulut_tr` | 1080p | 9418 | - |
| Digər | Sat 7 Turk | `Sat7Turk.cy` | `iptv_org_tr` | 720p | 5170 | - |
| Digər | Semerkand TV | `SemerkandTV.tr` | `dearbulut_tr` | 1080p | 9161 | - |
| Digər | Sercem TV | `SercemTV.tr` | `dearbulut_tr` | 1080p | 2916 | - |
| Digər | Sun RTV | `SunRTV.tr` | `dearbulut_tr` | 720p | 5149 | - |
| Digər | TBMM TV | `TBMMTV.tr` | `dearbulut_tr` | 720p | 5348 | - |
| Digər | Tempo TV | `TempoTV.tr` | `dearbulut_tr` | 720p | 5006 | - |
| Digər | Tivi 6 | `Tivi6.tr` | `dearbulut_tr` | 720p | 5088 | - |
| Digər | Ton TV | `TonTV.tr` | `dearbulut_tr` | 1080p | 5386 | - |
| Digər | Trabzon Buyuksehir Belediyesi TV | `TrabzonBuyuksehirBelediyesiTV.tr` | `dearbulut_tr` | 1080p | 3042 | - |
| Digər | TRT Arabi | `TRTArabi.tr` | `free_tv_tr` | 1080p | 7408 | - |
| Digər | TRT EBA Ortaokul | `extra-trtebaortaokul.tr` | `free_tv_tr` | 720p | 971 | - |
| Digər | TRT Genc | `TRTGenc.tr` | `dearbulut_tr` | 360p | 9227 | - |
| Digər | TRT Kurdî | `TRTKurdi.tr` | `free_tv_tr` | 720p | 5711 | - |
| Digər | TV 1 | `TV1.tr` | `dearbulut_tr` | 720p | 4690 | - |
| Digər | TV 264 | `TV264.tr` | `dearbulut_tr` | 1080p | 9258 | - |
| Digər | TV 4 | `TV4.tr` | `dearbulut_tr` | 1080p | 3815 | `iptvx_lite:tv4-ternopil` |
| Digər | TV 41 | `TV41.tr` | `dearbulut_tr` | 720p | 5120 | - |
| Digər | TV 42 | `TV42.tr` | `dearbulut_tr` | 480p | 3722 | - |
| Digər | TV 52 | `TV52.tr` | `dearbulut_tr` | 720p | 4657 | - |
| Digər | TV Den | `TVDen.tr` | `dearbulut_tr` | 468p | 3248 | - |
| Digər | Urfa Natik TV | `UrfaNatikTV.tr` | `dearbulut_tr` | 1080p | 5541 | - |
| Digər | Van 65 TV | `Van65TV.tr` | `dearbulut_tr` | 720p | 5239 | - |
| Digər | Vav TV | `VavTV.tr` | `dearbulut_tr` | 1080p | 9725 | - |
| Digər | YOL TV | `YOLTV.de` | `iptv_org_tr` | 720p | 3279 | - |
| Digər | Zarok TV | `ZarokTV.tr` | `dearbulut_tr` | 1080p | 3728 | - |
