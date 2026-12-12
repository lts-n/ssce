from pathlib import Path
import subprocess
import re


class Video:
    def __init__(self, path: Path):
        self.path = path

    def get_duration(self) -> float:
        result = subprocess.run(
            [
                "ffprobe",
                "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(self.path),
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        return float(result.stdout.strip())

    def divide(self):
        output_dir = Path("broadcast")
        output_dir.mkdir(exist_ok=True)

        existing = [int(p.stem) for p in output_dir.glob("*.mp4") if re.fullmatch(r"\d+", p.stem)]
        start = max(existing) + 1 if existing else 0

        duration = self.get_duration()

        if duration <= 30:
            output_path = output_dir / f"{start}.mp4"
            subprocess.run([
                "ffmpeg", "-y",
                "-i", str(self.path),
                "-c:v", "libx264",
                "-c:a", "aac",
                "-movflags", "+faststart",
                str(output_path),
            ], check=True)
        else:
            num_segments = int(duration // 30) + (1 if duration % 30 > 0 else 0)
            end = start + num_segments

            subprocess.run([
                "ffmpeg", "-y",
                "-i", str(self.path),
                "-c:v", "libx264",
                "-c:a", "aac",
                "-f", "segment",
                "-segment_time", "30",
                "-reset_timestamps", "1",
                "-segment_start_number", str(start),
                str(output_dir / "%d.mp4"),
            ], check=True)

            for i in range(start, end):
                seg = output_dir / f"{i}.mp4"
                if not seg.exists():
                    continue
                tmp = seg.with_suffix(".tmp.mp4")
                subprocess.run([
                    "ffmpeg", "-y",
                    "-i", str(seg),
                    "-c", "copy",
                    "-movflags", "+faststart",
                    "-f", "mp4",
                    str(tmp),
                ], check=True)
                tmp.replace(seg)

        self.path.unlink()