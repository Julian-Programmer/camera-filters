# Camera Filters

Real-time webcam filters with OpenCV. Switch filters with a single key press.

## Filters

| Key | Filter | Description |
|-----|--------|-------------|
| `P` | Preview | Raw mirrored feed |
| `B` | Blur | 13×13 box blur |
| `C` | Canny | Edge detection (thresholds 100/150) |
| `F` | Features | Shi-Tomasi corners (`goodFeaturesToTrack`) drawn as green circles |
| `Q` / `Esc` | Quit | |

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python video-camera-filters.py            # default webcam (index 0)
python video-camera-filters.py 1          # another camera index
python video-camera-filters.py video.mp4  # video file
```

## License

MIT
