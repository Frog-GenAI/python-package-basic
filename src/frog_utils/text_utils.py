"""
Text utility functions
"""


def greet(name: str = "World") -> str:
    """
    Generate a greeting message.
    
    Args:
        name: The name to greet (default: "World")
    
    Returns:
        A greeting string
    
    Example:
        >>> greet("Alice")
        'Hello, Alice!'
    """
    return f"Hello, {name}!"


def reverse_string(text: str) -> str:
    """
    Reverse a string.
    
    Args:
        text: The string to reverse
    
    Returns:
        The reversed string
    
    Example:
        >>> reverse_string("hello")
        'olleh'
    """
    return text[::-1]


def count_words(text: str) -> int:
    """
    Count the number of words in a string.
    
    Args:
        text: The text to count words in
    
    Returns:
        The number of words
    
    Example:
        >>> count_words("Hello world from Python")
        4
    """
    return len(text.split())

