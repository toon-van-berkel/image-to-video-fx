# ImageToVideoFX

**ImageToVideoFX** is a lightweight Python project that converts a static image into a smooth zoom-in video with optional background music.

## 🚀 Features

- 🔍 Smooth zoom-in effect using frame-by-frame cropping
- 🎵 Optional background music support (MP3)
- 🎬 Outputs high-quality MP4 video with audio sync
- ⚙️ Fully compatible with most video players (uses `libx264` and `yuv420p`)

## 📦 Installation

- Python 3.7+
- `moviepy`
- `Pillow`
- `numpy`

Install the package in an isolated environment with:

```bash
python -m pip install .
```

For development, install it in editable mode:

```bash
python -m pip install -e .
```

## ▶️ Usage

```bash
python image_to_video.py
```

The package and its command-line entry point use the same defaults:

```bash
image-to-video-fx
```

Both commands read `assets/input.jpg`, use `assets/audio.mp3` when it exists,
and write `output/result.mp4`. The Python API is available as
`image_to_video_fx.render(RenderConfig(...))`.

## 📄 License

ImageToVideoFX is licensed under the **PolyForm Noncommercial License 1.0.0**.

You may use, study, modify and redistribute the software for **noncommercial purposes**.

Commercial use requires separate permission from the copyright holder.

See [`LICENSE`](LICENSE) for the full terms.

