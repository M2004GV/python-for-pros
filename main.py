from dataclasses import dataclass
from datetime import date
from enum import StrEnum, auto


@dataclass
class Project:
    name: str
    slug: str
    archived: bool = False


class TaskStatus(StrEnum):
    planned = auto()
    in_progress = auto()
    blocked = auto()
    done = auto()


def dicionario():
    print("Hello from learn-python!")

    print(date.today())
    dia_semana = date.weekday(date.today())  # 0 Monday ... 6 Sunday

    correspondencia_dia_semana = {
        0: "Monday",
        1: "Terça",
        2: "Quarta",
        3: "Quinta",
        4: "Sexta",
        5: "Sábado",
        6: "Domingo",
    }

    print(correspondencia_dia_semana[dia_semana])


def build_project(name: str, **kwargs):
    project = {
        "name": name,
        "status": TaskStatus.planned,
    }

    project.update(kwargs)
    return project


def main():
    print(f"A  atividade está {TaskStatus.blocked}")

    build_project("Payments API", description="Does checkout", archived=False)


def validate_project_name(name: str) -> str:
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("Project name cannot be blank.")
    return cleaned


if __name__ == "__main__":
    main()

    f = open("tasks.txt")
    try:
        contents = f.read()
    finally:
        f.close()

    # context manager
    with open("tasks.txt") as f:
        contents = f.read()
