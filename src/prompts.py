# src/prompts.py

def build_evaluation_prompt(question: str, response: str) -> str:
    return f"""
You are an expert AI response evaluator.

Your task is to evaluate the quality of a candidate response to a user question.

Score the response on a scale of 1 to 5 for each category:
- accuracy
- clarity
- completeness
- reasoning
- tone

Definitions:
- accuracy: Is the response factually correct?
- clarity: Is the response easy to understand?
- completeness: Does it sufficiently answer the question?
- reasoning: Does the answer make logical sense?
- tone: Is the tone helpful and appropriate?

User Question:
{question}

Candidate Response:
{response}

Return your answer in this exact JSON format:
{{
  "accuracy": 1,
  "clarity": 1,
  "completeness": 1,
  "reasoning": 1,
  "tone": 1,
  "overall_score": 1.0,
  "justification": "short explanation"
}}
"""