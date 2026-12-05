import base64
import mimetypes
from pathlib import Path

import pytest
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import sync_playwright
import pytest_html
from config import base_url


def build_video_extra(video_path):
    video_path = Path(video_path)
    mime_type = mimetypes.guess_type(video_path)[0] or "video/mp4"
    extension = video_path.suffix.lstrip(".") or "mp4"
    video_content = base64.b64encode(video_path.read_bytes()).decode("ascii")
    return pytest_html.extras.video(
        video_content,
        name="Execution recording",
        mime_type=mime_type,
        extension=extension,
    )


def attach_video_to_report(report, video_path):
    extras = getattr(report, "extras", [])
    extras.append(build_video_extra(video_path))
    report.extras = extras


@pytest.fixture()
def page(request):
    p = sync_playwright().start()
    browser = None
    context = None
    page = None
    try:
        browser = p.chromium.launch(headless=False)
        recordings_dir = Path("screenshots") / "recordings"
        recordings_dir.mkdir(parents=True, exist_ok=True)
        context = browser.new_context(
            ignore_https_errors=True, record_video_dir=str(recordings_dir)
        )
        page = context.new_page()
        page.goto(base_url, wait_until="domcontentloaded")
        yield page
    finally:
        video = page.video if page else None
        call_report = getattr(request.node, "_call_report", None)
        if page and call_report and call_report.failed:
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)
            file_name = screenshots_dir / f"{request.node.name}.png"
            try:
                page.screenshot(path=str(file_name), timeout=5000)
            except PlaywrightError as error:
                call_report.sections.append(
                    ("Screenshot capture failed", str(error))
                )
            else:
                extras = getattr(call_report, "extras", [])
                extras.append(pytest_html.extras.image(str(file_name)))
                call_report.extras = extras

        try:
            if context:
                context.close()
                if video:
                    request.node._video_path = video.path()
        finally:
            try:
                if browser:
                    browser.close()
            finally:
                p.stop()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    video_path = getattr(item, "_video_path", None)

    if report.when == "call":
        item._call_report = report

    if video_path and (
        report.when == "teardown"
        or (report.when == "setup" and report.failed)
    ):
        attach_video_to_report(report, video_path)
