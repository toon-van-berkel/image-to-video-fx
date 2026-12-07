"""Configuration for image-to-video rendering."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RenderConfig:
    input_image: Path = Path("assets/input.jpg")
    audio_path: Path = Path("assets/audio.mp3")
    output_path: Path = Path("output/result.mp4")
    duration: float = 10
    fps: int = 24
    zoom_start: float = 1.0
    zoom_end: float = 1.2
    target_height: int = 1080

