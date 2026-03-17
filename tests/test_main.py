from hello_world.main import get_greeting

def test_get_greeting_default():
    assert get_greeting("World") == "Hello, World!"

def test_get_greeting_custom_name():
    assert get_greeting("Alice") == "Hello, Alice!"

def test_get_greeting_empty_string():
    assert get_greeting("") == "Hello, !"
