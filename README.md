# napari-video
[![napari hub](https://img.shields.io/endpoint?url=https://api.napari-hub.org/shields/napari_video)](https://napari-hub.org/plugins/napari_video)

Napari plugin for working with videos.

Uses [DAIO](https://github.com/danionella/daio) for frame-accurate seeking in MP4, MOV, and AVI videos.

## Installation
```shell
pip install "napari[all]" napari_video
```

## Usage
From a terminal:
```shell
napari --plugin napari_video video.avi
```

Or from within Python:
```python
import napari

viewer = napari.Viewer()
viewer.open("video.mp4", plugin="napari_video")
napari.run()
```

## Internals
The plugin passes DAIO's `VideoReader` to napari as a lazy RGB array with shape `(frames, height, width, 3)`.
