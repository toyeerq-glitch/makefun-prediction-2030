from pathlib import Path

# A 2030 prediction about a smart fridge that judges leftovers but still lets me eat cake at 2 a.m. for morale.
SENTENCE = "By 2030, my smart fridge will judge my leftovers, order kale, and still let me eat cake at 2 a.m. for morale."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
