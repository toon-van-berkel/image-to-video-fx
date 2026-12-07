"""Rendering implementation for ImageToVideoFX."""

from pathlib import Path
from typing import Optional

import numpy as np
from moviepy.editor import AudioFileClip, ImageClip, VideoClip
from PIL import Image

from .config import RenderConfig


def _prepare_image(path: Path) -> np.ndarray:
    """Load an image as RGB and crop it to an even-sized 16:9 frame."""
    with Image.open(path) as source:
        image = source.convert("RGB")
        width, height = image.size
        target_ratio = 16 / 9
        if width / height > target_ratio:
            new_width = int(height * target_ratio) // 2 * 2
            left = (width - new_width) // 2
            image = image.crop((left, 0, left + new_width, height))
        else:
            new_height = int(width / target_ratio) // 2 * 2
            top = (height - new_height) // 2
            image = image.crop((0, top, width, top + new_height))
        image = image.crop((0, 0, image.width // 2 * 2, image.height // 2 * 2))
        return np.asarray(image)


def render(config: Optional[RenderConfig] = None) -> Path:
    """Render a zooming MP4 according to *config* and return its output path."""
    config = config or RenderConfig()
    image = _prepare_image(Path(config.input_image))
    audio = None
    base_clip = ImageClip(image)
    zoomed = None
    try:
        if Path(config.audio_path).exists():
            audio = AudioFileClip(str(config.audio_path))
            final_duration = min(config.duration, audio.duration)
        else:
            final_duration = config.duration

        def frame(t):
            scale = config.zoom_start + (config.zoom_end - config.zoom_start) * (
                t / final_duration
            )
            height, width = image.shape[:2]
            new_width = int(width / scale)
            new_height = int(height / scale)
            x1 = (width - new_width) // 2
            y1 = (height - new_height) // 2
            cropped = image[y1 : y1 + new_height, x1 : x1 + new_width]
            return np.asarray(
                Image.fromarray(cropped).resize((width, height), Image.LANCZOS)
            )

        zoomed = VideoClip(frame, duration=final_duration).set_fps(config.fps)
        if audio:
            zoomed = zoomed.set_audio(audio.subclip(0, final_duration))

        output_path = Path(config.output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        zoomed.write_videofile(
            str(output_path),
            fps=config.fps,
            codec="libx264",
            audio_codec="aac",
            bitrate="5000k",
            preset="medium",
            ffmpeg_params=["-pix_fmt", "yuv420p"],
        )
        return output_path
    finally:
        if zoomed is not None:
            zoomed.close()
        base_clip.close()
        if audio is not None:
            audio.close()

