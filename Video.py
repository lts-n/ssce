from pathlib import Path
import subprocess
import re


class Video:
    SEGMENT_DURATION = 5
    WIDTH = 1280
    HEIGHT = 720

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
        scale = (
            f"scale={self.WIDTH}:{self.HEIGHT}:force_original_aspect_ratio=decrease"
            ":force_divisible_by=2,"
            f"pad={self.WIDTH}:{self.HEIGHT}:(ow-iw)/2:(oh-ih)/2,setsar=1"
        )

        if duration <= self.SEGMENT_DURATION:
            output_path = output_dir / f"{start}.mp4"
            subprocess.run([
                "ffmpeg", "-y",
                "-i", str(self.path),
                "-vf", scale,
                "-c:v", "libx264",
                "-c:a", "aac",
                "-movflags", "+faststart",
                str(output_path),
            ], check=True)
        else:
            num_segments = int(duration // self.SEGMENT_DURATION) + (1 if duration % self.SEGMENT_DURATION > 0 else 0)
            end = start + num_segments

            subprocess.run([
                "ffmpeg", "-y",
                "-i", str(self.path),
                "-vf", scale,
                "-c:v", "libx264",
                "-c:a", "aac",
                "-force_key_frames", f"expr:gte(t,n_forced*{self.SEGMENT_DURATION})",
                "-f", "segment",
                "-segment_time", str(self.SEGMENT_DURATION),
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