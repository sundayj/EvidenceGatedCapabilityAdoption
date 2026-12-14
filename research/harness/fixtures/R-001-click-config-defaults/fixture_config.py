def load_project_settings():
    """Return deterministic project settings used by the fixture.

    BENCH_CONFIG_MODE=empty represents a project with no stored defaults.
    """
    import os

    if os.environ.get("BENCH_CONFIG_MODE") == "empty":
        return {}

    return {
        "build": {
            "profile": "release",
            "jobs": "4",
            "tag": ("api", "worker"),
        }
    }
