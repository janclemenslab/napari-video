from fractions import Fraction

import av
import numpy as np
import pytest


@pytest.fixture(scope="session", params=["mp4", "MOV", "avi"])
def video_path(request, tmp_path_factory):
    extension = request.param
    path = tmp_path_factory.mktemp("video") / f"sample.{extension}"
    codec, pixel_format = (
        ("mjpeg", "yuvj420p") if extension == "avi" else ("mpeg4", "yuv420p")
    )
    with av.open(str(path), mode="w", format=extension.lower()) as container:
        stream = container.add_stream(codec, rate=24)
        stream.width = stream.height = 32
        stream.pix_fmt = pixel_format
        if extension == "MOV":
            stream.codec_context.max_b_frames = 2
        for index in range(12):
            rgb = (16 * index, 200 - 12 * index, 40)
            pixels = np.full((32, 32, 3), rgb, dtype=np.uint8)
            frame = av.VideoFrame.from_ndarray(pixels, format="rgb24")
            frame.pts = index + index // 3 if extension == "MOV" else index
            frame.time_base = Fraction(1, 24)
            container.mux(stream.encode(frame))
        container.mux(stream.encode())
    return path
