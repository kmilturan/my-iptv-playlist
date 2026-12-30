"""Unit tests for scripts/build_playlist.py."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.build_playlist import (  # noqa: E402
    Candidate,
    ChannelClassifier,
    ProbeResult,
    RawEntry,
    canonical_url_key,
    clean_channel_name,
    load_json,
    parse_m3u,
    score_candidate,
)


class TestM3UParsing(unittest.TestCase):
    def test_preserves_extvlcopt_and_metadata(self) -> None:
        sample = """#EXTM3U
#EXTINF:-1 tvg-id="ARB24.az@SD" tvg-logo="https://example.com/arb24.png" group-title="News",ARB 24 (1080p) [Geo-blocked]
#EXTVLCOPT:http-referrer=https://tvstream.az/
#EXTVLCOPT:http-user-agent=CustomUA/1.0
https://operativmm.az/tvs/arb24/stream/index.m3u8
"""
        entries = parse_m3u(sample, source_key="iptv_org_az", source_priority=92)
        self.assertEqual(len(entries), 1)
        e = entries[0]
        self.assertEqual(e.name, "ARB 24")
        self.assertTrue(e.geo_tagged)
        self.assertEqual(e.tvg_id, "ARB24.az@SD")
        self.assertEqual(e.tvg_logo, "https://example.com/arb24.png")
        self.assertEqual(len(e.vlcopts), 2)
        self.assertIn("#EXTVLCOPT:http-referrer=https://tvstream.az/", e.vlcopts)

    def test_clean_channel_name_strips_tags_and_prefixes(self) -> None:
        cleaned, geo, not247 = clean_channel_name("TR: Haber Global HD (720p) [Not 24/7]")
        self.assertEqual(cleaned, "Haber Global HD")
        self.assertFalse(geo)
        self.assertTrue(not247)

        cleaned2, geo2, _ = clean_channel_name("TRT Spor 2 Ⓖ")
        self.assertEqual(cleaned2, "TRT Spor 2")
        self.assertTrue(geo2)


class TestCanonicalUrlAndScoring(unittest.TestCase):
    def test_canonical_url_key_ignores_scheme_and_sid(self) -> None:
        a = "http://dogus.daioncdn.net/startv/startv.m3u8?app=abc&sid=111"
        b = "https://dogus.daioncdn.net/startv/startv.m3u8?app=abc&sid=222"
        self.assertEqual(canonical_url_key(a), canonical_url_key(b))

    def test_scoring_prefers_https_hd_and_lower_latency(self) -> None:
        https_hd = Candidate(
            channel_id="TRT1.tr",
            name="TRT 1",
            group="Türkiyə",
            url="https://tv-trt1.medya.trt.com.tr/master.m3u8",
            source_priority=96,
            probe=ProbeResult(ok=True, height=1080, width=1920, has_audio=True, latency_ms=500),
        )
        http_ip_sd = Candidate(
            channel_id="TRT1.tr",
            name="TRT 1",
            group="Türkiyə",
            url="http://185.10.10.10/trt1/index.m3u8",
            source_priority=80,
            probe=ProbeResult(ok=True, height=480, width=854, has_audio=True, latency_ms=4000),
        )
        self.assertGreater(score_candidate(https_hd, set()), score_candidate(http_ip_sd, set()))


class TestClassifier(unittest.TestCase):
    def setUp(self) -> None:
        self.cfg = load_json(ROOT / "config" / "channels.json")
        self.clf = ChannelClassifier(self.cfg)

    def test_azstar_not_classified_as_turkish_star_tv(self) -> None:
        entry = RawEntry(
            name="Star TV",
            url="http://live.azstartv.com/azstar/smil:azstar.smil/playlist.m3u8",
            source_key="dearbulut_az",
        )
        match = self.clf.match(entry)
        self.assertIsNotNone(match)
        cid, name, group, _ = match
        self.assertEqual(cid, "AzstarTV.az")
        self.assertEqual(group, "Azərbaycan")

    def test_trt_spor_and_yildiz_are_distinct(self) -> None:
        spor = self.clf.match(RawEntry(name="TRT Spor", url="https://tv-trtspor1.medya.trt.com.tr/master.m3u8"))
        yildiz = self.clf.match(RawEntry(name="TRT Spor Yıldız", url="https://trt.daioncdn.net/trtspor-yildiz/master.m3u8"))
        spor2 = self.clf.match(RawEntry(name="TRT Spor 2", url="https://tv-trtspor2.medya.trt.com.tr/master.m3u8"))
        htspor = self.clf.match(RawEntry(name="HTSpor TV", url="https://example.com/htspor.m3u8"))
        self.assertEqual(spor[0], "TRTSpor.tr")
        self.assertEqual(yildiz[0], "TRTSporYildiz.tr")
        self.assertEqual(spor2[0], "TRTSporYildiz.tr")
        self.assertEqual(htspor[0], "HTSpor.tr")

    def test_atv_disambiguates_az_vs_tr(self) -> None:
        az = self.clf.match(RawEntry(name="ATV", url="https://lives.atv.az:5443/ATV_TV_STREAM/streams/atvcanli.m3u8", source_key="free_tv_az"))
        tr = self.clf.match(RawEntry(name="ATV", url="https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/atv/atv.m3u8", source_key="free_tv_tr"))
        self.assertEqual(az[0], "AzadTV.az")
        self.assertEqual(tr[0], "ATV.tr")

    def test_excludes_paid_and_foreign_channels(self) -> None:
        self.assertIsNone(self.clf.match(RawEntry(name="beIN Sports 1 HD", url="https://example.com/bein1.m3u8")))
        self.assertIsNone(self.clf.match(RawEntry(name="S Sport", url="https://example.com/ssport.m3u8")))
        self.assertIsNone(self.clf.match(RawEntry(name="IR: Test TV", url="https://example.ir/live.m3u8")))

    def test_no_false_positive_az_or_tr_in_fallback_group(self) -> None:
        entry = RawEntry(
            name="Cool Travel",
            url="https://example.com/travel.m3u8",
            group_title="Travel",
            source_key="free_tv_tr",
        )
        match = self.clf.match(entry)
        self.assertIsNotNone(match)
        self.assertEqual(match[2], "Digər")

    def test_animation_maps_to_kids_and_docs(self) -> None:
        entry = RawEntry(
            name="Some Cartoon",
            url="https://example.com/cartoon.m3u8",
            group_title="Animation",
            source_key="dearbulut_tr",
        )
        match = self.clf.match(entry)
        self.assertIsNotNone(match)
        self.assertEqual(match[2], "Uşaq və Sənədli")

    def test_now_matches_nowtv_tr(self) -> None:
        match = self.clf.match(RawEntry(name="NOW", url="https://example.com/now.m3u8", source_key="dearbulut_tr"))
        self.assertIsNotNone(match)
        self.assertEqual(match[0], "NOWTV.tr")


if __name__ == "__main__":
    unittest.main()
