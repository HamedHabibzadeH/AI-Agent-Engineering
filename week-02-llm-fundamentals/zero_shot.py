from prompt_builder import build_prompt


def build_classification_propmt(sensor_data: str) -> str:

    return build_prompt(
        role="You are an industrial minotor assistant.",
        task="Classify the machine status.",
        context="Industrial motor monitoring system.",
        input_data=sensor_data,
        constraints=(
            "Use only the provided sensor data.",
            "Classify as Normal, Warning, or Critical."
        ),
        output_format="Return only the category."
    )


if __name__ == "__main__":
    sensor_data = (
        "Motor temperature: 110°C\n"
        "Maximum safety temperature: 85°C\n"
    )

    prompt = build_classification_propmt(sensor_data)
    print(prompt)
