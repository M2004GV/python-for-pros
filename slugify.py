def slugify(name: str) -> str:
    return name.strip().lower().replace(" ", "-")

def add(a: int, b: int) -> int:
    return a + b


def greet(name: str) -> None:
    print(f"Hello, {name}")



project_name: str = "release-tracker"
counts: dict[str, int] = {}