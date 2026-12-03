import pytest

from timeplus import Environment


def test_default_address_is_timeplus_cloud():
    env = Environment().workspace("ws")
    assert env._conf().host == "https://us.timeplus.cloud/ws/api"


def test_address_then_workspace():
    env = Environment().address("https://host.example").workspace("default")
    assert env._conf().host == "https://host.example/default/api"


def test_workspace_then_address():
    env = Environment().workspace("default").address("https://host.example")
    assert env._conf().host == "https://host.example/default/api"


def test_address_without_workspace():
    assert Environment().address("https://host.example")._conf().host == "https://host.example/api"


def test_address_trailing_slash_is_dropped():
    env = Environment().address("https://host.example/").workspace("default")
    assert env._conf().host == "https://host.example/default/api"


def test_apikey_is_sent_as_header_value():
    key = "k" * 60
    assert Environment().apikey(key)._conf().api_key["X-Api-Key"] == key


@pytest.mark.parametrize("key", ["", "short", "k" * 59, "k" * 61])
def test_apikey_of_wrong_length_is_rejected(key):
    with pytest.raises(ValueError, match="60 characters"):
        Environment().apikey(key)


def test_username_and_password():
    conf = Environment().username("user").password("secret")._conf()
    assert (conf.username, conf.password) == ("user", "secret")


def test_setters_chain():
    env = Environment()
    assert env.address("https://h").workspace("w").username("u").password("p") is env
