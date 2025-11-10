"""
Tests for text_utils module
"""

from frog_utils.text_utils import greet, reverse_string, count_words


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_with_name():
    assert greet("Alice") == "Hello, Alice!"


def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("Python") == "nohtyP"


def test_count_words():
    assert count_words("Hello world") == 2
    assert count_words("Hello world from Python") == 4
    assert count_words("") == 1  # empty string splits to ['']

