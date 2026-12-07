import av
import numpy as np
import pytest
from daio.video import VideoReader
from napari.components import ViewerModel
from napari.settings import get_settings
from npe2 import PluginManager

from napari_video.napari_video import napari_get_reader


@pytest.mark.parametrize("path", ["movie.mp4", "movie.MOV", "movie.Avi"])
def test_recognizes_supported_paths(path):
    assert callable(napari_get_reader(path))


@pytest.mark.parametrize("path", ["movie.tif", "movie.mp4.bak", ["a.mp4", "b.mp4"]])
def test_declines_unsupported_paths(path):
    assert napari_get_reader(path) is None


@pytest.fixture
def viewer(monkeypatch):
    monkeypatch.setattr(get_settings().experimental, "async_", False)
    PluginManager.instance().discover()
    return ViewerModel()


def test_corrupt_video_fails_to_open_without_adding_a_layer(viewer, tmp_path):
    path = tmp_path / "broken.mp4"
    path.write_bytes(b"corrupt video")
    with pytest.raises(av.FFmpegError):
        viewer.open(path, plugin="napari_video")
    assert len(viewer.layers) == 0


def test_napari_opens_and_scrubs_rgb_video(viewer, video_path):
    with av.open(str(video_path)) as container:
        expected = [frame.to_ndarray(format="rgb24")[0, 0] for frame in container.decode(video=0)]

    [layer] = viewer.open(video_path, plugin="napari_video")
    with layer.data as video:
        try:
            assert layer.source.reader_plugin == "napari_video"
            assert layer.rgb and layer.ndim == 3
            assert type(video) is VideoReader
            assert layer.data.shape == (12, 32, 32, 3)
            for index in (11, 0, 6, 2, 10):
                viewer.dims.set_current_step(0, index)
                np.testing.assert_array_equal(layer.thumbnail[16, 16, :3], expected[index])
            layer.contrast_limits = (32, 200)
            layer.reset_contrast_limits(mode="data")
            assert tuple(layer.contrast_limits) == (0, 255)
        finally:
            viewer.layers.remove(layer)
