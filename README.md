# YouTube MP4 Downloader

CLI утилита для скачивания видео с YouTube в формате MP4.

## Установка

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Использование

```bash
python download_youtube.py "https://www.youtube.com/watch?v=VIDEO_ID" --output ./downloads
```

По умолчанию видео сохраняется в текущую директорию.
