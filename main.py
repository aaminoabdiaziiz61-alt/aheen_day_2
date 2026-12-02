def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to Python Project Setup, Git, and GitHub Workflow."


def add_numbers(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    print(greet("Developer"))
    print("2 + 3 =", add_numbers(2, 3))
