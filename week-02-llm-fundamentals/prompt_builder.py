def build_prompt(
    role: str,
    task: str,
    context: str,
    input_data: str,
    constraints: str,
    output_format: str
) -> str:

    prompt = f"""
Role:
{role}

Task:
{task}

Context:
{context}

Input Data:
{input_data}

Constraints:
{constraints}

Output Format:
{output_format}
"""

    return prompt.strip()


if __name__ == "__main__":

    prompt = build_prompt(
        role="You are a control systems engineer.",
        task="Analyze the stability of the system.",
        context="The system is a continuous-time mobile robot.",
        input_data="System poles: -2, -3, +1",
        constraints="Do not invent missing information.",
        output_format="Return stability status and reason."
    )

    print(prompt)
