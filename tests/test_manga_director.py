"""Manga Director routing, timeline and comparison checks. No media is rendered."""
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import Mock, call, patch

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
GUIDE = REF / "manga-director.md"
SAMPLE = REF / "manga-timeline.md"
CLI = ROOT / "scripts" / "manga_timeline.py"
HEADER = "| Strip | In | Out | Layout | Shots | File |\n| --- | --- | --- | --- | --- | --- |\n"
ROW = "| M01 | 0 | 71 | TRIPTYCH | S01,S02 | M01_v1.png |\n"
NEXT = "| M02 | 71 | 116 | PAIR | S02 | M02_v1.png |\n"


def read(path):
    return path.read_text(encoding="utf-8")


class MangaRoutingTests(unittest.TestCase):
    def test_embedded_mode_and_routes(self):
        self.assertIn("Manga Director", read(ROOT / "SKILL.md").split("---", 2)[1])
        for path in (ROOT / "README.md", ROOT / "SKILL.md", *(
            REF / (name + ".md") for name in ("knowledge-routing", "intake-and-brief",
                "storyboard-to-video", "video-and-continuity", "photo-and-storyboard",
                "cinematic-orchestration", "qa-and-delivery", "happywan", "kling-4.5-preview")
        )):
            with self.subTest(path=path.name):
                self.assertIn("manga-director.md", read(path), path.name)

    def test_both_handoffs_and_clean_sources(self):
        self.assertTrue(GUIDE.is_file())
        guide = read(GUIDE)
        for item in ("HappyWan", "Kling 4.5 Preview", "happywan.md", "kling-4.5-preview.md",
                     "manga-timeline.md", "manga-ink.md", "manga_strip.py", "manga_timeline.py",
                     "1920×1080", "1920×960", "1920×2040", "только план", "без генерации"):
            self.assertIn(item, guide, item)
        self.assertIn("supportsReferences", read(REF / "kling-4.5-preview.md"))
        for page in (GUIDE, SAMPLE, REF / "manga-ink.md"):
            for link in re.findall(r"\]\(([^)#\s]+)", read(page)):
                if "://" not in link:
                    self.assertTrue((page.parent / link).is_file(), link)


class MangaTimelineTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(CLI.is_file(), "Missing timeline checker")
        from scripts import manga_timeline
        self.tool = manga_timeline

    def test_reference_timing(self):
        strips = self.tool.parse_timeline(read(SAMPLE))
        self.assertEqual([s.start for s in strips],
                         [0, 71, 116, 207, 278, 390, 462, 520, 578, 654, 750, 894])
        self.assertEqual(strips[-1].end, 967)
        self.assertEqual([s.layout for s in strips].count("PAIR"), 1)
        self.assertEqual(strips[2].layout, "PAIR")
        self.assertEqual(strips[10].layout, "REACTION")

    def test_cli_plan_needs_no_assets_or_project_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run([sys.executable, str(CLI), str(SAMPLE)], cwd=tmp,
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("967", result.stdout)
            self.assertIn("40.292", result.stdout)
            self.assertEqual([], list(Path(tmp).iterdir()))

    def test_cli_rejects_output_without_video(self):
        errors = io.StringIO()
        with (patch.object(sys, "argv", [str(CLI), str(SAMPLE), "--out", "compare.mp4"]),
              patch.object(subprocess, "run") as process, redirect_stderr(errors),
              self.assertRaises(SystemExit) as exc):
            self.tool.main()
        self.assertEqual(exc.exception.code, 2)
        self.assertIn("--video", errors.getvalue())
        process.assert_not_called()

    def test_reject_bad_map(self):
        for bad in ("", HEADER, HEADER + ROW + HEADER + ROW, HEADER + ROW + ROW,
                    HEADER + NEXT, HEADER + ROW + NEXT.replace("71", "72"),
                    HEADER + ROW + NEXT.replace("71", "70"), HEADER + ROW.replace("71", "0"),
                    HEADER + ROW.replace("71", "71.5"), HEADER + ROW.replace("M01_v1", "../a"),
                    HEADER + ROW.replace("TRIPTYCH", "WRONG"), HEADER + ROW.replace("S01,S02", ""),
                    HEADER + ROW + NEXT.replace("M02 |", "M01 |"), HEADER + ROW + "| bad |"):
            with self.subTest(value=bad), self.assertRaises(ValueError):
                self.tool.parse_timeline(bad)

    def test_master_guards(self):
        valid = dict(width=1920, height=1080, nb_frames="116", r_frame_rate="24/1",
                     avg_frame_rate="24/1", sample_aspect_ratio="1:1")
        self.tool.validate_master(valid, 116)
        for change in ({"height": 2040}, {"avg_frame_rate": "23/1"}, {"nb_frames": "117"},
                       {"r_frame_rate": "60/1"}, {"sample_aspect_ratio": "2:1"},
                       {"side_data_list": [{"rotation": 90}]}, {"start_time": "0.500000"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.tool.validate_master({**valid, **change}, 116)

    def test_compare_command_preserves_order_and_audio(self):
        strips = self.tool.parse_timeline(HEADER + ROW + NEXT)
        args = self.tool.command(Path("movie.mp4"), (Path("1.png"), Path("2.png")),
                                 strips, Path("comparison.mp4"))
        graph = args[args.index("-filter_complex") + 1]
        self.assertLess(args.index("1.png"), args.index("2.png"))
        self.assertIn("stop=70", graph)
        self.assertIn("stop=44", graph)
        self.assertIn("concat=n=2", graph)
        self.assertIn("vstack", graph)
        self.assertIn("0:a:0?", args)
        self.assertIn("-n", args)
        self.assertEqual(args.count("-max_pixels"), args.count("-i"))
        self.assertEqual("comparison.mp4", args[-1])

    def test_never_export_implicitly(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(self.tool, "export") as render:
            output = Path(tmp) / "comparison.mp4"
            with redirect_stdout(io.StringIO()):
                self.tool.run(SAMPLE, None, None)
                with self.assertRaises(ValueError):
                    self.tool.run(SAMPLE, None, output)
                with patch.object(Path, "exists", return_value=True), self.assertRaises(FileExistsError):
                    self.tool.run(SAMPLE, Path(tmp) / "movie.mp4", output)
            render.assert_not_called()


class TimelineMediaTests(unittest.TestCase):
    """Exercise I/O contracts with metadata only. Never open or create media."""

    def setUp(self):
        from scripts import manga_timeline
        self.tool = manga_timeline
        self.rows = self.tool.parse_timeline(HEADER + ROW + NEXT)
        self.master = dict(width=1920, height=1080, nb_read_frames="116",
                           r_frame_rate="24/1", avg_frame_rate="24/1")
        self.still = dict(codec_name="png", width=1920, height=960, nb_read_frames="1")
        self.video = ROOT / "clean master.mov"
        self.output = ROOT / "compare.mp4"
        self.boards = tuple(REF / row.file for row in self.rows)

    def test_local_probe_counts_frames_and_rejects_unreadable_streams(self):
        with patch.object(Path, "is_file", return_value=False) as exists, patch.object(
                subprocess, "run") as run:
            with self.assertRaises(ValueError):
                self.tool.probe(self.video, "mov")
            run.assert_not_called()
            exists.return_value = True
            data = json.dumps({"streams": [self.master]})
            run.return_value = subprocess.CompletedProcess([], 0, data, "")
            self.assertEqual(self.tool.probe(self.video, "mov"), self.master)
            args = run.call_args.args[0]
            self.assertEqual(args[0], "ffprobe")
            self.assertEqual(args[args.index("-protocol_whitelist") + 1], "file")
            self.assertIn("-count_frames", args)
            self.assertIn("-max_pixels", args)
            self.assertIn("start_time", args[args.index("-show_entries") + 1])
            self.assertIn(str(self.video), args)
            for response in ((1, data, ""), (0, data, "decode failed"), (0, "{}", ""),
                             (0, '{"streams":[{},{}]}', ""), (0, "bad JSON", "")):
                run.return_value = subprocess.CompletedProcess([], *response)
                with self.subTest(response=response), self.assertRaises(ValueError):
                    self.tool.probe(self.video, "mov")

    def test_check_inputs_rejects_wrong_streams_and_linked_strips(self):
        with patch.object(self.tool, "probe") as probe, patch.object(
                Path, "is_symlink", return_value=False) as linked:
            with self.assertRaises(ValueError):
                self.tool.check_inputs(self.video.with_suffix(".webm"), self.boards, self.rows)
            probe.assert_not_called()
            probe.side_effect = (self.master, self.still, self.still)
            self.tool.check_inputs(self.video, self.boards, self.rows)
            self.assertEqual(probe.call_args_list, [call(self.video, "mov"),
                             *(call(path, "png_pipe") for path in self.boards)])
            for change in ({"codec_name": "mjpeg"}, {"width": 960}, {"height": 1080},
                           {"nb_read_frames": "2", "nb_frames": "1"}):
                probe.side_effect = (self.master, self.still, {**self.still, **change})
                with self.subTest(change=change), self.assertRaises(ValueError):
                    self.tool.check_inputs(self.video, self.boards, self.rows)
            probe.side_effect = (self.master,)
            linked.return_value = True
            with self.assertRaises(ValueError):
                self.tool.check_inputs(self.video, self.boards, self.rows)

    def test_run_exports_only_after_input_checks_and_explicit_output(self):
        with (patch.object(Path, "exists", return_value=False),
              patch.object(Path, "is_symlink", return_value=False),
              patch.object(self.tool, "check_inputs") as check,
              patch.object(self.tool, "export") as export, redirect_stdout(io.StringIO())):
            plan = Mock(spec=Path, suffix=".md")
            plan.stat.return_value.st_size = 256
            plan.read_text.return_value = HEADER + ROW + NEXT
            plan.resolve.return_value = SAMPLE
            self.tool.run(plan, self.video, None)
            check.assert_called_once_with(self.video, self.boards, self.rows)
            export.assert_not_called()
            check.side_effect = ValueError("bad input")
            with self.assertRaises(ValueError):
                self.tool.run(plan, self.video, self.output)
            export.assert_not_called()
            check.side_effect = None
            self.tool.run(plan, self.video, self.output)
            export.assert_called_once_with(self.video, self.boards, self.rows, self.output)

    def test_publish_requires_successful_encode_and_validated_comparison(self):
        with (patch.object(subprocess, "run") as encode, patch.object(self.tool, "probe") as probe,
              patch.object(self.tool.os, "link") as publish,
              patch.object(tempfile, "TemporaryDirectory") as tmp, redirect_stdout(io.StringIO())):
            tmp.return_value.__enter__.return_value = str(ROOT / "mock-output")
            args = self.video, self.boards, self.rows, self.output
            encode.side_effect = subprocess.CalledProcessError(1, "ffmpeg")
            with self.assertRaises(subprocess.CalledProcessError):
                self.tool.export(*args)
            probe.assert_not_called()
            publish.assert_not_called()
            encode.side_effect = None
            for invalid in (self.master, {**self.master, "height": 2040, "nb_read_frames": "115"}):
                probe.return_value = invalid
                with self.assertRaises(ValueError):
                    self.tool.export(*args)
                publish.assert_not_called()
            probe.return_value = {**self.master, "height": 2040}
            self.tool.export(*args)
            staged = Path(encode.call_args.args[0][-1])
            self.assertNotEqual(staged, self.output)
            self.assertTrue(encode.call_args.kwargs["check"])
            probe.assert_called_with(staged, "mov")
            publish.assert_called_once_with(staged, self.output)
