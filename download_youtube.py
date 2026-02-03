#!/usr/bin/env python3
"""Download YouTube videos in MP4 format using yt-dlp."""

from __future__ import annotations

import argparse
from pathlib import Path

from yt_dlp import YoutubeDL


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Скачивание видео с YouTube в формате MP4.",
    )
    parser.add_argument("url", help="Ссылка на видео YouTube")
    parser.add_argument(
        "--output",
        "-o",
        default=".",
        help="Папка для сохранения (по умолчанию текущая)",
    )
    return parser.parse_args()


def download(url: str, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_template = str(output_dir / "%(title)s.%(ext)s")

    ydl_opts = {
        "outtmpl": output_template,
        "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]",
        "merge_output_format": "mp4",
        "noplaylist": True,
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def main() -> None:
    args = parse_args()
    download(args.url, Path(args.output))


if __name__ == "__main__":
    main()
