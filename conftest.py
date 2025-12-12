import os
import json
import shutil
from pathlib import Path
from datetime import datetime
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright, Playwright
import allure
from methods.decorators import get_pw_artifacts_cfg
load_dotenv()
# ---------------- environment ------------------
@pytest.fixture(scope="session")
def config():
    return {
        "base_url": os.getenv("BASE_URL"),
        "headless": os.getenv("HEADLESS", "false").lower() == "true",}
# ---------------- test data (json loader) ------------------
@pytest.fixture(scope="session")
def test_data():
    data_dir = Path(__file__).parent / "data"
    all_data = {}
    for file_path in data_dir.glob("*.json"):
        key = file_path.stem
        with file_path.open("r", encoding="utf-8") as f:
            all_data[key] = json.load(f)
    return all_data
# ---------------- playwright instance ------------------
@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p
# ---------------- hook: store test result on node ------------------
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep) 
# ---------------- helper: optional allure attach ------------------
def _try_allure_attach(file_path: str, name: str, attachment_type: str):
    try:
        import allure 
        from allure_commons.types import AttachmentType  
        at = getattr(AttachmentType, attachment_type, None)
        if at is None:
            return
        with open(file_path, "rb") as f:
            allure.attach(f.read(), name=name, attachment_type=at)
    except Exception:
        pass

# ---------------- main fixture: maximized chromium + artifacts ------------------
@pytest.fixture
def page_max_Chromium(request, playwright_instance: Playwright, config):
    cfg = get_pw_artifacts_cfg(request.node)

    artifacts_dir = Path("artifacts")
    traces_dir = artifacts_dir / "traces"
    videos_dir = artifacts_dir / "videos"
    # (optional) if you want disk screenshots too:
    shots_dir = artifacts_dir / "screenshots"
    for d in (traces_dir, videos_dir, shots_dir):
        d.mkdir(parents=True, exist_ok=True)

    # Unique prefix
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    test_name = request.node.name.replace("/", "_").replace("\\", "_")
    prefix = f"{test_name}_{ts}"

    browser = playwright_instance.chromium.launch(
        # use headless from config if you want to control UI mode
        headless=config["headless"],            # 🔧 if you prefer default headless, you can omit this line
        args=["--start-maximized"],
    )

    context_kwargs = {"no_viewport": True}

    # video
    if cfg.video:
        context_kwargs["record_video_dir"] = str(videos_dir)

    context = browser.new_context(**context_kwargs)

    # trace
    if cfg.trace:
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()

    yield page

    # -------- teardown --------
    # detect failure across all phases (setup/call/teardown)
    rep_setup    = getattr(request.node, "rep_setup", None)
    rep_call     = getattr(request.node, "rep_call", None)
    rep_teardown = getattr(request.node, "rep_teardown", None)
    failed = any([
        bool(rep_setup and rep_setup.failed),
        bool(rep_call and rep_call.failed),
        bool(rep_teardown and rep_teardown.failed),
    ])

    # screenshot on fail (optional: save to disk + attach to allure)
    if failed and cfg.screenshot_on_fail:
        try:
            screenshot_path = str(shots_dir / f"{prefix}.png")
            page.screenshot(path=screenshot_path, full_page=True)
            print(f"[artifacts] Saved screenshot: {screenshot_path}")
            _try_allure_attach(screenshot_path, name=f"Screenshot - {test_name}", attachment_type="PNG")
        except Exception as e:
            print(f"[artifacts] Failed to save screenshot: {e}")

    # stop trace (save only on fail unless keep_on_pass)
    if cfg.trace:
        try:
            if failed or cfg.keep_on_pass:
                trace_path = str(traces_dir / f"{prefix}.zip")
                context.tracing.stop(path=trace_path)
                print(f"[artifacts] Saved trace: {trace_path}")
                _try_allure_attach(trace_path, name=f"Trace - {test_name}", attachment_type="ZIP")
            else:
                context.tracing.stop()
        except Exception as e:
            print(f"[artifacts] Trace stop error: {e}")

    # close context to finalize video (IMPORTANT)
    try:
        context.close()
    except Exception as e:
        print(f"[artifacts] Context close error: {e}")

    # move/attach video
    if cfg.video:
        try:
            vp = page.video.path()
            video_path = str(videos_dir / f"{prefix}.webm")
            shutil.move(vp, video_path)
            print(f"[artifacts] Saved video: {video_path}")

            if failed or cfg.keep_on_pass:
                _try_allure_attach(video_path, name=f"Video - {test_name}", attachment_type="WEBM")
            else:
                try:
                    os.remove(video_path)
                    print(f"[artifacts] Deleted video (keep_on_pass=False & test passed): {video_path}")
                except OSError:
                    pass
        except Exception as e:
            print(f"[artifacts] Video handling error: {e}")

    try:
        browser.close()
    except Exception as e:
        print(f"[artifacts] Browser close error: {e}")
