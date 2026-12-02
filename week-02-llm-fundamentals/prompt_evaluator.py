def evaluate_prompt(prompt: str) -> dict[str, bool]:

    required_sections = [
        "Role:",
        "Task:",
        "Context:",
        "Input Data:",
        "Constraints:",
        "Output Format:"
    ]

    evaluation = {}

    for section in required_sections:

        evaluation[section] = section in prompt

    return evaluation


def calculate_score(evaluation: dict[str, bool]) -> float:

    total_sections = len(evaluation)

    passed_sections = sum(evaluation.values())

    score = (passed_sections / total_sections) * 100

    return score


def get_missing_sections(
    evaluation: dict[str, bool]
) -> list[str]:

    missing_sections = []

    for section, passed in evaluation.items():

        if not passed:

            missing_sections.append(section)

    return missing_sections


if __name__ == "__main__":

    prompt = """
Role:
You are an industrial monitoring assistant.

Task:
Analyze the motor temperature.

Constraints:
Do not invent information.
"""

    results = evaluate_prompt(prompt)

    for section, passed in results.items():

        print(f"{section} {passed}")
    score = calculate_score(results)

    missing = get_missing_sections(results)

    print(f"\nPrompt Score: {score:.2f}%")

    print("\nMissing Sections:")

    for section in missing:

        print(f"- {section}")
