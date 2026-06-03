import anthropic

def evaluate_responses(question: str, response_a: str, response_b: str) -> dict:
    """
    Uses Claude to evaluate and compare two AI responses on a given question.
    Scores each on accuracy, clarity, and instruction-following (1-10).
    """
    client = anthropic.Anthropic()

    prompt = f"""You are an expert AI response evaluator. Compare the two responses below to the given question.

Question: {question}

Response A:
{response_a}

Response B:
{response_b}

Evaluate each response on three criteria (score 1-10):
1. Accuracy – Is the information correct and reliable?
2. Clarity – Is the response easy to understand?
3. Instruction-Following – Does it directly address the question?

Respond in this exact format:
RESPONSE_A_ACCURACY: [score]
RESPONSE_A_CLARITY: [score]
RESPONSE_A_INSTRUCTION_FOLLOWING: [score]
RESPONSE_B_ACCURACY: [score]
RESPONSE_B_CLARITY: [score]
RESPONSE_B_INSTRUCTION_FOLLOWING: [score]
WINNER: [A or B or TIE]
REASONING: [2-3 sentence explanation]
"""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=512,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = message.content[0].text
    result = {"raw": raw}

    for line in raw.strip().splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            result[key.strip()] = value.strip()

    return result


def print_evaluation(result: dict):
    print("\n" + "="*50)
    print("       AI RESPONSE EVALUATION RESULTS")
    print("="*50)

    scores = [
        ("Response A", "RESPONSE_A_ACCURACY", "RESPONSE_A_CLARITY", "RESPONSE_A_INSTRUCTION_FOLLOWING"),
        ("Response B", "RESPONSE_B_ACCURACY", "RESPONSE_B_CLARITY", "RESPONSE_B_INSTRUCTION_FOLLOWING"),
    ]

    for label, acc, clar, inst in scores:
        print(f"\n{label}:")
        print(f"  Accuracy:              {result.get(acc, 'N/A')}/10")
        print(f"  Clarity:               {result.get(clar, 'N/A')}/10")
        print(f"  Instruction-Following: {result.get(inst, 'N/A')}/10")

    print(f"\nWinner:    {result.get('WINNER', 'N/A')}")
    print(f"Reasoning: {result.get('REASONING', 'N/A')}")
    print("="*50 + "\n")


if __name__ == "__main__":
    # Example evaluation
    question = "What are three benefits of regular exercise?"

    response_a = (
        "Exercise is good for you. It helps your heart and makes you feel better. "
        "You should try to work out a few times a week."
    )

    response_b = (
        "Regular exercise offers three key benefits: (1) Improved cardiovascular health "
        "by strengthening the heart and lowering blood pressure, (2) Enhanced mental "
        "well-being through the release of endorphins that reduce stress and anxiety, "
        "and (3) Better weight management by boosting metabolism and burning calories."
    )

    print(f"Question: {question}\n")
    print(f"Response A: {response_a}\n")
    print(f"Response B: {response_b}")

    result = evaluate_responses(question, response_a, response_b)
    print_evaluation(result)
