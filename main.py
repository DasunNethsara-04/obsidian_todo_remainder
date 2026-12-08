import datetime
from pathlib import Path
from pprint import pprint
from typing import Any

import pyttsx3

# setup TTS engine
engine: Any | pyttsx3.Engine = pyttsx3.init("sapi5")


def talk(text: str) -> None:
    engine.say(text)
    engine.runAndWait()


def is_same_date(date: str) -> bool:
    parts: list[str] = date.split(".")
    # date format: dd.mm.YYYY
    date_obj: datetime.date = datetime.date(int(parts[2]), int(parts[1]), int(parts[0]))
    date_string: str = date_obj.strftime("%d.%m.%Y")
    return date_string == datetime.date.today().strftime("%d.%m.%Y")


def load_markdown_file(file_name: str) -> list[str]:
    file_path: Path = Path(file_name)
    if not file_path.exists():
        raise FileNotFoundError

    with open(file_path, "r") as file:
        content: list[str] = file.readlines()
    return content


def get_todos(file_content: list[str]) -> dict[str, dict[str, list[str]]]:
    # format of the data structure for todos
    # todos = {
    #     "27.09.2026": {
    #         "completed": [
    #             "Draw two SOLIDWORKS 3D model.",
    #             "Implement non-blocking LED blink program using timers and counters.",
    #         ],
    #         "incomplete": ["Read one research paper on tea withering."],
    #     },
    #     "28.09.2026": {
    #         "completed": [],
    #         "incomplete": [],
    #     }
    # }
    # for line in file_content:
    todos: dict[str, dict[str, list[str]]] = {}
    date: str = ""
    for line in file_content:
        line = line.replace("\n", "")
        if line.startswith("###"):
            _, date = line.split(" ")
            if date not in todos:
                todos[date] = {}

        if line.startswith("- "):
            # todo item starts with "- "
            # check if the todo item is a completed one or not
            # if the line starts with "[x]", then it is a completed one
            # if the line starts with "[ ]", then it is incompleted one
            line = line.replace("- ", "")
            if line.startswith("[x]"):
                # this is a completed todo
                if "completed" not in todos[date]:
                    todos[date]["completed"] = []
                todos[date]["completed"].append(
                    line.replace("[x] ", "").replace("\n", "")
                )
            elif line.startswith("[ ]"):
                # this is a incomplete todo
                if "incomplete" not in todos[date]:
                    todos[date]["incomplete"] = []
                todos[date]["incomplete"].append(
                    line.replace("[ ] ", "").replace("\n", "")
                )
    return todos


def main() -> None:
    content: list[str] = load_markdown_file("Daily Progress.md")
    todos = get_todos(content)
    pprint(todos)


if __name__ == "__main__":
    main()
