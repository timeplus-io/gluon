import pytest

from timeplus import Environment


def test_defaults_are_a_local_timeplus_enterprise():
    assert Environment()._conf().host == "http://localhost:8000/default/api"


def test_workspace_only():
    assert Environment().workspace("ws")._conf().host == "http://localhost:8000/ws/api"


def test_address_then_workspace():
    env = Environment().address("https://host.example").workspace("default")
    assert env._conf().host == "https://host.example/default/api"


def test_workspace_then_address():
    env = Environment().workspace("default").address("https://host.example")
    assert env._conf().host == "https://host.example/default/api"


def test_address_without_workspace_uses_the_default_workspace():
    assert Environment().address("https://host.example")._conf().host == "https://host.example/default/api"


def test_address_trailing_slash_is_dropped():
    env = Environment().address("https://host.example/").workspace("default")
    assert env._conf().host == "https://host.example/default/api"


@pytest.mark.parametrize("key", ["tpk_abcdefghijkl_" + "x" * 43, "k" * 60, "short-key"])
def test_apikey_is_sent_as_header_value(key):
    # the key's format belongs to the server; any non-empty string is passed on
    assert Environment().apikey(key)._conf().api_key["X-Api-Key"] == key


@pytest.mark.parametrize("key", ["", "   ", None, 123])
def test_empty_or_non_string_apikey_is_rejected(key):
    with pytest.raises(ValueError, match="non-empty string"):
        Environment().apikey(key)


def test_username_and_password():
    conf = Environment().username("user").password("secret")._conf()
    assert (conf.username, conf.password) == ("user", "secret")


def test_setters_chain():
    env = Environment()
    assert env.address("https://h").workspace("w").username("u").password("p") is env
