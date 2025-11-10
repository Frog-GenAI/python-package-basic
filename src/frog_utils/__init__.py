"""
Frog Utils - Simple Python utility package
"""

__version__ = "1.0.0"
__author__ = "Frog-GenAI"

from .text_utils import greet, reverse_string, count_words
from .math_utils import add, multiply, factorial

__all__ = [
    "greet",
    "reverse_string",
    "count_words",
    "add",
    "multiply",
    "factorial",
]

