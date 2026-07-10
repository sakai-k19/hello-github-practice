from greet import greet


def test_greet_includes_name():
    assert "World" in greet("World")


def test_greet_says_welcome():
    assert "Welcome" in greet("World")


if __name__ == "__main__":
    test_greet_includes_name()
    test_greet_says_welcome()
    print("All tests passed.")
