from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from napari.types import ReaderFunction


def video_file_reader(path: str):
    """Return a lazy RGB image layer for a video file."""
    from daio.video import VideoReader

    video = VideoReader(path, format="rgb24")
    return [(video, {"name": path, "rgb": True}, "image")]


def napari_get_reader(path: str | list[str]) -> ReaderFunction | None:
    """Select the reader for a supported single video path."""
    if isinstance(path, str) and path.lower().endswith((".mp4", ".mov", ".avi")):
        return video_file_reader
    return None
