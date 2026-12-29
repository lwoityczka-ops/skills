import copy
import csv
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]/"social-media-studio"
spec=importlib.util.spec_from_file_location("studio",ROOT/"scripts/studio.py")
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
BRIEF=s.read_json(ROOT/"assets/example-brief.json")

class StudioTests(unittest.TestCase):
    def test_demo_brief_and_invalid_claim(self):
        self.assertEqual(s.validate_brief(BRIEF)["id"],"career-small-experiment")
        b=copy.deepcopy(BRIEF);b["claims"]=[{"text":"unsupported","source_url":"","observed_date":"2026-12-29"}]
        with self.assertRaises(ValueError):s.validate_brief(b)
    def test_unsafe_data_and_missing_timezone(self):
        b=copy.deepcopy(BRIEF);b["data_classification"]="confidential"
        with self.assertRaises(ValueError):s.validate_brief(b)
        b=copy.deepcopy(BRIEF);b["scheduled_at"]="2026-12-30T08:00:00"
        with self.assertRaises(ValueError):s.validate_brief(b)
    def test_demo_review_cannot_approve_placeholder(self):
        with tempfile.TemporaryDirectory() as root:
            root=Path(root);s.write_json(root/"manifest.json",{})
            with patch.object(s,"validate_package",return_value=({"variants":["stick"]},BRIEF)):
                with self.assertRaises(ValueError):s.approve(root,"Reviewer","stick",True)
    def test_tampering_invalidates_approval_and_no_external_publish(self):
        b=copy.deepcopy(BRIEF)
        for p in b["platforms"].values():p["account"]="SYNTHETIC_TEST_ACCOUNT"
        with tempfile.TemporaryDirectory() as root:
            root=Path(root);(root/"stick.mp4").write_bytes(b"test media")
            s.write_json(root/"brief.json",b);s.write_json(root/"platform-copy.json",b["platforms"])
            (root/"review.md").write_text("review");(root/"scene-timing.srt").write_text("timings")
            media={"width":720,"height":1280,"codec":"h264","duration":16.0,"audio":False}
            m={"schema":1,"id":b["id"],"variants":["stick"],"media":{"stick":media},"files":s.file_records(root,["stick"])}
            s.write_json(root/"manifest.json",m)
            with patch.object(s,"probe",return_value=media):
                with self.assertRaises(ValueError):s.approve(root,"Synthetic reviewer","stick",False)
                s.approve(root,"Synthetic reviewer","stick",True)
                h=s.read_json(s.handoff(root))
                self.assertFalse(h["published"]);self.assertEqual(h["status"],"approved-for-manual-upload")
                (root/"review.md").write_text("changed")
                with self.assertRaises(ValueError):s.handoff(root)
    def test_metrics_separate_platform_and_keep_missing(self):
        a=s.analyze(ROOT/"assets/example-metrics.csv")
        self.assertEqual(len(a),3)
        yt=next(x for x in a if x["platform"]=="youtube-shorts")
        self.assertIsNone(yt["per_view_rates"]["saves"]["rate"]);self.assertTrue(all(x["synthetic"] for x in a))
        ig=next(x for x in a if x["platform"]=="instagram" and x["format"]=="stick")
        self.assertAlmostEqual(ig["view_weighted_watch_fraction"],0.5625)
    def test_duplicate_measurement_rejected(self):
        with tempfile.TemporaryDirectory() as root:
            p=Path(root)/"metrics.csv"
            lines=(ROOT/"assets/example-metrics.csv").read_text().splitlines()
            p.write_text("\n".join([lines[0],lines[1],lines[1]])+"\n")
            with self.assertRaises(ValueError):s.analyze(p)
if __name__=="__main__":unittest.main()
