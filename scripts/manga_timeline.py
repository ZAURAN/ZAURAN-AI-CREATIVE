"""Check manga timing (24 fps). Only --video plus --out assembles existing media."""
import argparse
import json
import os
import re
import subprocess
import tempfile
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

if __package__:
    from .manga_strip import LAYOUTS
else:
    from manga_strip import LAYOUTS

FPS = 24
HEADER = ("Strip", "In", "Out", "Layout", "Shots", "File")
MAX_STRIPS = 64
INPUT_GUARDS = ("-protocol_whitelist", "file", "-max_pixels", str(4096 * 2160))


@dataclass(frozen=True)
class Strip:
    name: str
    start: int
    end: int
    layout: str
    shots: str
    file: str


def cells(line):
    text = line.strip()
    if not text.startswith("|") or not text.endswith("|"):
        return ()
    return tuple(cell.strip() for cell in text[1:-1].split("|"))


def parse_row(line, number):
    row = cells(line)
    if len(row) != len(HEADER):
        raise ValueError(f"Expected six columns on line {number}")
    name, start, end, layout, shots, file = row
    if not re.fullmatch(r"M[0-9]{2,4}", name) or layout not in LAYOUTS:
        raise ValueError(f"Invalid strip ID or layout on line {number}")
    if not all(re.fullmatch(r"[0-9]{1,7}", s) for s in (start, end)):
        raise ValueError(f"Use integer frame indices on line {number}")
    if not re.fullmatch(r"[A-Za-z0-9_-]+(,[A-Za-z0-9_-]+)*", shots):
        raise ValueError(f"Invalid shot list on line {number}")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}\.png", file):
        raise ValueError(f"Expected a local PNG basename on line {number}")
    return Strip(name, int(start), int(end), layout, shots, file)


def parse_timeline(text):
    lines = text.splitlines()
    headers = [i for i, line in enumerate(lines) if cells(line) == HEADER]
    if len(headers) != 1:
        raise ValueError("Expected one Markdown table: " + " | ".join(HEADER))
    top = headers[0] + 1
    rule = cells(lines[top]) if top < len(lines) else ()
    if len(rule) != len(HEADER) or not all(re.fullmatch(r":?-{3,}:?", c) for c in rule):
        raise ValueError("Expected Markdown column separators")
    rows = tuple(parse_row(line, n) for n, line in enumerate(lines[top + 1:], top + 2)
                 if line.strip())
    if not 1 <= len(rows) <= MAX_STRIPS or rows[-1].end > 24 * 60 * FPS:
        raise ValueError(f"Provide 1–{MAX_STRIPS} strips and at most 24 minutes per map")
    if len({row.name for row in rows}) != len(rows):
        raise ValueError("Strip IDs must be unique")
    for i, row in enumerate(rows):
        expected = rows[i - 1].end if i else 0
        if row.start != expected or row.end <= row.start:
            raise ValueError(f"{row.name}: expected start {expected} and an exclusive end after it")
    return rows


def probe(path, demuxer):
    if not path.is_file():
        raise ValueError(f"Missing input: {path}")
    fields = ("stream=width,height,r_frame_rate,avg_frame_rate,nb_frames,nb_read_frames,"
              "sample_aspect_ratio,start_time,codec_name:stream_side_data=rotation")
    args = ["ffprobe", "-v", "error", *INPUT_GUARDS, "-f", demuxer,
            "-select_streams", "v:0", "-count_frames", "-show_entries", fields,
            "-of", "json", str(path.resolve())]
    result = subprocess.run(args, capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=300)
    if result.returncode or result.stderr.strip():
        raise ValueError(f"Cannot read {path}: {result.stderr.strip()}")
    streams = json.loads(result.stdout).get("streams", [])
    if len(streams) != 1:
        raise ValueError(f"Expected a video stream: {path}")
    return streams[0]


def frame_count(stream):
    return str(stream.get("nb_read_frames", stream.get("nb_frames")))


def validate_master(stream, frames, *, height=1080):
    if Fraction(stream.get("start_time", "0")) != 0:
        raise ValueError("Start the video at timestamp zero to preserve audio sync")
    if (stream.get("width"), stream.get("height")) != (1920, height):
        raise ValueError(f"Expected 1920x{height} video, without scaling or cropping")
    if (stream.get("sample_aspect_ratio", "1:1") not in ("1:1", "N/A") or
            any(side.get("rotation") for side in stream.get("side_data_list", []))):
        raise ValueError("Use unrotated square pixels")
    for field in ("r_frame_rate", "avg_frame_rate"):
        if Fraction(stream.get(field, "0")) != FPS:
            raise ValueError("Use a constant 24 fps master")
    if frame_count(stream) != str(frames):
        raise ValueError(f"Timeline ends at {frames}, video has {frame_count(stream)} frames")


def check_inputs(video, boards, rows):
    if video.suffix.lower() not in (".mp4", ".mov"):
        raise ValueError("Use a local MP4 or MOV master")
    validate_master(probe(video, "mov"), rows[-1].end)
    for path in boards:
        if path.is_symlink() or path.resolve().parent != path.parent:
            raise ValueError(f"Expected a regular local strip: {path}")
        meta = probe(path, "png_pipe")
        if (meta.get("codec_name"), meta.get("width"), meta.get("height"),
                frame_count(meta)) != ("png", 1920, 960, "1"):
            raise ValueError(f"Expected a single 1920x960 PNG: {path}")


def graph(rows):
    # A still supplies frame one. Pad by n-1, then reset the concat clock by frame index.
    clock = "settb=1/24,setpts=N,setsar=1,format=yuv420p"
    stills = tuple(
        f"[{i}:v:0]setsar=1,format=yuv420p,tpad=stop_mode=clone:stop={row.end-row.start-1}[b{i}]"
        for i, row in enumerate(rows, 1))
    inputs = "".join(f"[b{i}]" for i in range(1, len(rows) + 1))
    return ";".join((f"[0:v:0]{clock}[top]", *stills,
                     f"{inputs}concat=n={len(rows)}:v=1:a=0,{clock}[bottom]",
                     "[top][bottom]vstack=inputs=2:shortest=1,"
                     "drawbox=x=0:y=1077:w=iw:h=6:color=black:t=fill[compare]"))


def command(video, boards, rows, output):
    images = [part for path in boards for part in
              (*INPUT_GUARDS, "-f", "png_pipe", "-framerate", "24", "-i", str(path))]
    return ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-n", *INPUT_GUARDS,
            "-f", "mov", "-i", str(video), *images, "-filter_complex_threads", "2",
            "-filter_complex", graph(rows), "-map", "[compare]", "-map", "0:a:0?",
            "-map_metadata", "-1", "-map_chapters", "-1", "-r", "24", "-t",
            f"{rows[-1].end / FPS:.9f}", "-c:v", "libx264", "-crf", "16", "-pix_fmt",
            "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(output)]


def export(video, boards, rows, output):
    # Publish a validated file without replacing an existing target, even in a race.
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        movie = Path(tmp).resolve() / "comparison.mp4"
        subprocess.run(command(video, boards, rows, movie), check=True)
        validate_master(probe(movie, "mov"), rows[-1].end, height=2040)
        os.link(movie, output)
    print(f"Saved {output}")


def run(plan, video, output):
    if output is not None:
        if video is None or output.suffix.lower() != ".mp4":
            raise ValueError("--out requires --video and a new .mp4 filename")
        if output.exists() or output.is_symlink():
            raise FileExistsError(f"Output already exists: {output}")
    if plan.suffix.lower() != ".md" or plan.stat().st_size > 256 * 1024:
        raise ValueError("Use a Markdown timeline up to 256 KiB")
    rows = parse_timeline(plan.read_text(encoding="utf-8-sig"))
    for row in rows:
        print(f"{row.name} [{row.start},{row.end}) {row.layout} -> {row.shots} {row.file}")
    print(f"{len(rows)} strips, {rows[-1].end} frames, {rows[-1].end / FPS:.3f} s at {FPS} fps")
    if video is None:
        return
    boards = tuple(plan.resolve().parent / row.file for row in rows)
    check_inputs(video.resolve(), boards, rows)
    print("Master and strip metadata OK")
    if output is not None:
        export(video.resolve(), boards, rows, output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="Markdown map ending in the strip table")
    parser.add_argument("--video", type=Path, help="Also check the clean master and local strips")
    parser.add_argument("--out", type=Path, help="Export comparison MP4. Default: check only.")
    args = parser.parse_args()
    try:
        run(args.plan, args.video, args.out)
    except (ValueError, OSError, RuntimeError, subprocess.SubprocessError, ZeroDivisionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
