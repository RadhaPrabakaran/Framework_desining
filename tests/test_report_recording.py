import base64
from pathlib import Path
from types import SimpleNamespace

import conftest


def test_build_video_extra_embeds_recording_and_detects_mime_type(tmp_path):
    video_path = tmp_path / "recording.webm"
    video_path.write_bytes(b"video")

    extra = conftest.build_video_extra(video_path)

    assert extra["format_type"] == "video"
    assert extra["name"] == "Execution recording"
    assert extra["mime_type"] == "video/webm"
    assert extra["extension"] == "webm"
    assert base64.b64decode(extra["content"]) == b"video"


def test_attach_video_to_report_adds_recording_to_report(tmp_path):
    video_path = tmp_path / "recording.mp4"
    video_path.write_bytes(b"video")
    report = SimpleNamespace(extras=[])

    conftest.attach_video_to_report(report, video_path)

    assert len(report.extras) == 1
    assert report.extras[0]["format_type"] == "video"
