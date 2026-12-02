from pathlib import Path


def load_template(filename: str) -> str:

    template_path = (
        Path(__file__).parent / "templates" / filename
    )

    return template_path.read_text(encoding="utf-8")


if __name__ == "__main__":

    template = load_template("industrial_monitoring.txt")

    prompt = template.format(
        equipment="Motor",
        temperature=110,
        max_temperature=85,
        vibration=8
    )

    print(prompt.strip())
