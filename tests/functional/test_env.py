import os


def test_environment_matches_the_settings(test_environment):
    conf = test_environment._conf()
    host = os.environ["TIMEPLUS_HOST"].rstrip("/")
    workspace = os.environ.get("TIMEPLUS_WORKSPACE") or "default"
    assert conf.host == f"{host}/{workspace}/api"
    if os.environ.get("TIMEPLUS_API_KEY"):
        assert conf.api_key["X-Api-Key"] == os.environ["TIMEPLUS_API_KEY"]
    else:
        assert conf.username == os.environ.get("TIMEPLUS_USERNAME")
