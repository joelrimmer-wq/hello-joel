import sys


def greet(name):
    print(f"Hello, {name}! Have a great day.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python greet.py <name>")
        sys.exit(1)
    greet(sys.argv[1])
