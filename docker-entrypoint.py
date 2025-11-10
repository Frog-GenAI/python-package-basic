#!/usr/bin/env python3
"""
Simple entry point script to demonstrate the frog_utils package in a container.
"""

import time
from frog_utils import greet, add, multiply, factorial, reverse_string, count_words

def main():
    print("=" * 50)
    print("🐸 Frog Utils Demo")
    print("=" * 50)
    
    # Text utilities demo
    print("\n📝 Text Utilities:")
    print(f"  - {greet('Docker')}")
    print(f"  - Reverse 'Python': {reverse_string('Python')}")
    print(f"  - Word count in 'Hello from container': {count_words('Hello from container')}")
    
    # Math utilities demo
    print("\n🔢 Math Utilities:")
    print(f"  - 5 + 3 = {add(5, 3)}")
    print(f"  - 4 × 7 = {multiply(4, 7)}")
    print(f"  - 5! = {factorial(5)}")
    
    print("\n✅ Package is working correctly!")
    print("=" * 50)
    
    # Keep container running
    print("\n⏳ Container will keep running... (Press Ctrl+C to stop)")
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n👋 Shutting down...")

if __name__ == "__main__":
    main()

