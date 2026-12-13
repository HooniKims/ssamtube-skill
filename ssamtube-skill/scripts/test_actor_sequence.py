"""본편 연기 재생의 타이밍·합성·입력 오류를 작은 임시 프레임으로 검사한다."""
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from PIL import Image

import scene_templates as st
from motion_engine import Fr, Video


class ActorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.cfg = dict(frames=".", count=5, fps=4, line=0, offset=0.5,
                        contact_frame=2, hold=0.25, anchor=[1, 5], at=[4, 7])
        self.timing = dict(dur=2, sents=[[0.5, 1.6]])
        self.bg = Image.new("RGB", (16, 10))
        for i in range(5):
            img = Image.new("RGBA", (8, 6))
            img.putpixel((1, 5), (255, 255, 255, 255))
            img.putpixel((2 + i, 2), (255, 0, 0, 255))
            img.save(self.root / f"{i:04d}.png")

    def actor(self, layout="concept", **changes):
        scene = dict(layout=layout, actor={**self.cfg, **changes})
        return st.ActorSequence(scene, self.timing, self.root)

    @patch("scene_templates.FPS", 8)
    @patch("motion_engine.FPS", 8)
    def test_video_once_and_hold(self):
        actor = self.actor()
        video = Video.__new__(Video)
        video.p = Mock(stdin=io.BytesIO())
        indices = []

        def draw(fr, t):
            i = actor.draw(fr, t)
            if fr.dry:
                indices.append(i)

        with patch.object(actor, "_read", wraps=actor._read) as read:
            self.assertEqual(video.scene(draw, 2, self.bg), (16, 6))
            self.assertEqual(read.call_count, 5)
        self.assertEqual(indices, [None] * 4 + [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 4, 4])
        raw = video.p.stdin.getvalue()
        stride = len(self.bg.tobytes())
        for tick, index in enumerate(indices):
            rgb = raw[tick * stride:(tick + 1) * stride]
            if index is None:
                self.assertEqual(rgb, self.bg.tobytes())
                continue
            frame = Image.frombytes("RGB", self.bg.size, rgb)
            self.assertEqual(frame.getpixel((4, 7)), (255, 255, 255))
            self.assertEqual(frame.getpixel((5 + index, 4)), (255, 0, 0))
        self.assertIsNone(actor.draw(Fr(self.bg, True), 2))

    def test_round_playback_and_hold_together(self):
        for fps, expected in ((30, 45), (60, 90)):
            with self.subTest(fps=fps), patch.object(st, "FPS", fps):
                actor = self.actor()
                self.assertEqual((actor.start, actor.stop), (fps // 2, 2 * fps))
                fr = Fr(self.bg, True)
                indices = [actor.draw(fr, i / fps) for i in range(actor.start, actor.stop)]
                self.assertEqual(len(indices), expected)
                self.assertEqual(sorted(set(indices)), list(range(5)))
                self.assertEqual(indices[fps // 2], 2)
                self.assertEqual(indices[-1], 4)
                self.assertIsNone(actor.draw(fr, 2))
                with self.assertRaisesRegex(ValueError, "장면을 벗어"):
                    self.actor(hold=0.25 + 1 / fps)

    @patch("scene_templates.FPS", 30)
    def test_round_end_at_odd_start_tick(self):
        # 5장 / 4fps와 30장 / 24fps는 모두 1.25초다. 끝의 반 틱이 양쪽으로 반올림된다.
        for hold, stop in ((0.5, 68), (0, 52)):
            with self.subTest(hold=hold):
                self.timing["dur"] = 0.5 + 1.25 + hold
                actor = self.actor(hold=hold)
                self.assertEqual((actor.start, actor.stop), (15, stop))
                fr = Fr(self.bg, True)
                self.assertEqual(actor.draw(fr, (stop - 1) / 30), 4)
                self.assertIsNone(actor.draw(fr, stop / 30))

    def test_last_source_frame_survives_rounding(self):
        for fps in (30, 60):
            with self.subTest(fps=fps), patch.object(st, "FPS", fps):
                actor = self.actor(fps=fps - 1, hold=0)
                fr = Fr(self.bg, True)
                indices = [actor.draw(fr, i / fps) for i in range(actor.start, actor.stop + 1)]
                self.assertEqual(indices, [0, 0, 1, 2, 3, 4, None])

    @patch("scene_templates.FPS", 10)
    def test_fractional_ratio_and_scene_local_cue(self):
        self.timing.update(start=100, sents=[[0.1, 0.2], [0.7, 1.3]])
        actor = self.actor(line=1, offset=0.3, fps=6, hold=0)
        fr = Fr(self.bg, True)
        self.assertEqual([actor.draw(fr, i / 10) for i in range(5, 16)],
                         [None, 0, 0, 1, 1, 2, 3, 3, 4, None, None])

    @patch("scene_templates.FPS", 8)
    def test_any_sync_frame_without_mandatory_hold(self):
        del self.cfg["hold"]
        for cue in (0, 4):
            actor = self.actor(contact_frame=cue, fps=8)
            fr = Fr(self.bg, True)
            self.assertEqual(actor.draw(fr, 1), cue)
            self.assertIsNone(actor.draw(fr, 1 + (5 - cue) / 8))

    def test_script_does_not_assign_stock_motion(self):
        template = Path(__file__).resolve().parents[1] / "templates/script.json"
        for scene in json.loads(template.read_text(encoding="utf-8"))["scenes"]:
            self.assertNotIn("actor", scene)

    @patch("scene_templates.FPS", 8)
    def test_reject_bad_plan(self):
        for changes in (dict(layout="recording"), dict(count=6), dict(count=4),
                        dict(fps=0), dict(fps=9), dict(line=-1), dict(line=1),
                        dict(offset=-1), dict(offset=1.2), dict(offset=float("nan")),
                        dict(contact_frame=-1), dict(contact_frame=5), dict(hold=-1),
                        dict(hold=1), dict(offset=0, contact_frame=3), dict(at=[0, 0]),
                        dict(anchor=[8, 5]), dict(frames="missing")):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.actor(**changes)

    def test_reject_missing_timing(self):
        for timing in ({}, {"dur": 2}, {"dur": 2, "sents": []},
                       {"dur": 2, "sents": [[0.5]]}):
            self.timing = timing
            with self.subTest(timing=timing), self.assertRaises(ValueError):
                self.actor()

    def test_reject_whole_sprite_translation(self):
        sprite = Image.new("RGBA", (3, 3))
        sprite.putpixel((0, 0), (0, 192, 180, 255))
        sprite.putpixel((2, 2), (254, 130, 0, 120))
        for i, xy in enumerate([(0, 0), (5, 0), (5, 3), (0, 3), (2, 1)]):
            img = Image.new("RGBA", (8, 6), (0, i, 0, 0))
            img.alpha_composite(sprite, xy)
            img.save(self.root / f"{i:04d}.png")
        with self.assertRaisesRegex(ValueError, "통째 이동"):
            self.actor()

    def test_reject_broken_or_static_frames(self):
        mid = self.root / "0002.png"
        mid.unlink()
        with self.assertRaises(ValueError):
            self.actor()
        for im in (Image.new("RGB", (8, 6)), Image.new("RGBA", (8, 6)),
                   Image.new("RGBA", (8, 6), "white"), Image.new("RGBA", (7, 6))):
            im.save(mid)
            with self.assertRaises(ValueError):
                self.actor()
        for i in range(5):
            im = Image.new("RGBA", (8, 6), (i, 0, 0, 0))
            im.putpixel((1, 5), (255, 255, 255, 255))
            im.save(self.root / f"{i:04d}.png")
        with self.assertRaisesRegex(ValueError, "연기 프레임"):
            self.actor()


if __name__ == "__main__":
    unittest.main()
