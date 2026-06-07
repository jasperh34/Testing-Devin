from hello import message


def test_message():
    assert message() == "Hello from clean webhook test"
