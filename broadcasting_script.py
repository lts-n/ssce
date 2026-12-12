import subprocess
import time
import shutil
from pathlib import Path

SCHEDULE_DIR = Path("./broadcast")
BROADCAST_DIR = Path("./broadcast")
MAIN = BROADCAST_DIR / "main.mp4"


def get_duration(path: Path) -> float:
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return float(result.stdout.strip())


def get_playlist():
    files = [p for p in SCHEDULE_DIR.glob("*.mp4") if p.name != "main.mp4"]
    return sorted(files, key=lambda p: int(p.stem))


def play_once():
    BROADCAST_DIR.mkdir(exist_ok=True)
    playlist = get_playlist()

    if not playlist:
        print("No videos found in broadcast/")
        return

    for video in playlist:
        print(f"Broadcasting: {video.name}")

        tmp = MAIN.with_suffix(".tmp")
        shutil.copy2(video, tmp)
        tmp.replace(MAIN)

        duration = get_duration(MAIN)
        time.sleep(duration)

        print(f"DONE: {video.name}")

    print("FINISHED\n")


def main():
    BROADCAST_DIR.mkdir(exist_ok=True)

    while True:
        playlist = get_playlist()

        if not playlist:
            print("No videos found in broadcast/")
            time.sleep(5)
            continue

        for video in playlist:
            print(f"Broadcasting: {video.name}")

            tmp = MAIN.with_suffix(".tmp")
            shutil.copy2(video, tmp)
            tmp.replace(MAIN)

            duration = get_duration(MAIN)
            time.sleep(duration)

            print(f"DONE: {video.name}")

        print("RESTARTING LOOP...\n")