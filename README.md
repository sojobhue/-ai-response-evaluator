# AI Response Evaluator

A Python tool that uses the Claude API to evaluate and compare AI-generated responses. Given a question and two responses, it scores each on **accuracy**, **clarity**, and **instruction-following**, then declares a winner with reasoning.

## Why I Built This

As an AI Evaluation Contributor, I spend time comparing model outputs and making consistent, well-reasoned judgments. I built this tool to automate that workflow — it mirrors the same rubric I use manually, but powered by Claude.

## Features

- Scores two responses on three criteria (1–10 scale)
- Picks a winner or calls a tie
- Returns a brief explanation of the reasoning
- Easy to extend with custom questions and responses

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/sojobhue/ai-response-evaluator.git
cd ai-response-evaluator
```

**2. Install dependencies**
```bash
pip install anthropic
```

**3. Set your Anthropic API key**
```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

Get a key at [console.anthropic.com](https://console.anthropic.com)

## Usage

Run the included example:
```bash
python evaluator.py
```

Or import it into your own script:
```python
from evaluator import evaluate_responses, print_evaluation

result = evaluate_responses(
    question="Explain how photosynthesis works.",
    response_a="Plants use sunlight to make food.",
    response_b="Photosynthesis is the process by which plants convert sunlight, water, and CO2 into glucose and oxygen using chlorophyll in their cells."
)

print_evaluation(result)
```

## Example Output

```
==================================================
       AI RESPONSE EVALUATION RESULTS
==================================================

Response A:
  Accuracy:              6/10
  Clarity:               7/10
  Instruction-Following: 5/10

Response B:
  Accuracy:              9/10
  Clarity:               9/10
  Instruction-Following: 10/10

Winner:    B
Reasoning: Response B directly addressed all aspects of the question
           with accurate scientific detail and clear structure.
           Response A was too vague to be genuinely useful.
==================================================
```

## Tech Stack

- Python 3.8+
- [Anthropic Python SDK](https://github.com/anthropic/anthropic-sdk-python)
- Model: `claude-opus-4-6`

## Author

Sohan Boddupalli — [GitHub](https://github.com/sojobhue)
