def calculate_cost(
    input_tokens: int,
    output_tokens: int,
    input_price: float,
    output_price: float
) -> dict:

    input_cost = (input_tokens / 1_000_000) * input_price
    output_cost = (output_tokens / 1_000_000) * output_price

    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": input_cost + output_cost
    }


if __name__ == "__main__":

    result = calculate_cost(
        input_tokens=100_000,
        output_tokens=20_000,
        input_price=0.10,
        output_price=0.40
    )

    print("Input Cost:", result["input_cost"])
    print("Output Cost:", result["output_cost"])
    print("Total Cost:", result["total_cost"])
