"""一个简单的示例程序：打印问候语。"""


def greet(name: str) -> str:
    """返回针对 name 的问候语。"""
    return f"Hello, {name}! Welcome to new-world."


if __name__ == "__main__":
    print(greet("GitHub"))
