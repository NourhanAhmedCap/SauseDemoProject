from dataclasses import dataclass

@dataclass
class PWArtifactsConfig:
    trace: bool = True
    video: bool = True
    screenshot_on_fail: bool = True
    keep_on_pass: bool = False


def pw_artifacts(
    trace=True,
    video=True,
    screenshot_on_fail=True,
    keep_on_pass=False,
):
    cfg = PWArtifactsConfig(trace, video, screenshot_on_fail, keep_on_pass)

    def decorator(fn):
        setattr(fn, "_pw_artifacts_cfg", cfg)
        return fn

    return decorator


def get_pw_artifacts_cfg(node):
    fn = getattr(node, "function", None)
    return getattr(fn, "_pw_artifacts_cfg", PWArtifactsConfig(False, False, True, False))