from prompt_builder import build_prompt


def build_shot_prompt(
    sensor_data: str,
    examples: list[dict[str, str]]
) -> str:

    examples_text = ""

    for i, example in enumerate(examples, start=1):

        examples_text += (
            f"Example {i}:\n"
            f"Input: {example['input']}\n"
            f"Output: {example['output']}\n\n"
        )

    input_data = (
        f"{examples_text}"
        f"Now classify:\n{sensor_data}"
    )

    return build_prompt(
        role="You are an industrial monitoring assistant.",
        task="Classify the machine status.",
        context="Industrial motor monitoring system.",
        input_data=input_data,
        constraints=(
            "Use only the provided information. "
            "Classify as Normal, Warning, or Critical."
        ),
        output_format="Return only the category."
    )


if __name__ == "__main__":

    examples = [
        {
            "input": "Motor temperature is 60 C.",
            "output": "Normal"
        },
        {
            "input": "Motor temperature is 90 C.",
            "output": "Warning"
        },
        {
            "input": "Motor temperature is 110 C.",
            "output": "Critical"
        }
    ]

    sensor_data = "Motor temperature is 95 C."

    prompt = build_shot_prompt(
        sensor_data,
        examples
    )

    print(prompt)
