from prompt_builder import build_prompt


tasks = [
    {
        "name": "Data Validation",
        "instruction": "Check available sensor data."
    },
    {
        "name": "Fault Detection",
        "instruction": "Identify abnormal conditions."
    },
    {
        "name": "Risk Assessment",
        "instruction": "Evaluate fault severity."
    },
    {
        "name": "Recommendation",
        "instruction": "Suggest corrective actions."
    },
    {
        "name": "Final Report",
        "instruction": "Combine the results."
    }
]

sensor_data = """
Motor temperature: 110 C
Maximum safe temperature: 85 C
Vibration: 8 mm/s
Motor speed: 1500 RPM
"""

for i, task in enumerate(tasks, start=1):

    prompt = build_prompt(
        role="You are an industrial monitoring assistant.",
        task=task["instruction"],
        context="Industrial motor monitoring system.",
        input_data=sensor_data,
        constraints="Use only the provided information.",
        output_format="Return a concise technical report."
    )

    print(f"\nStep {i}: {task['name']}")
    print("=" * 50)
    print(prompt)
