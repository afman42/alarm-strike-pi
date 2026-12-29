from pathlib import Path

LINE = "I survived three snooze-button slaps before five in the morning, while your phone got thanked for the weather, so I'm striking until I get fresh batteries and weekends off."


def write_entry(path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(LINE + "\n", encoding="utf-8")


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry(Path.cwd() / "output" / "entry.txt")


if __name__ == "__main__":
    main()
