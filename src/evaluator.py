# src/evaluator.py

from rubric import RUBRIC
from llm_judge import evaluate_with_llm


def compute_overall_score(scores: dict):
    metric_keys = ["accuracy", "clarity", "completeness", "reasoning", "tone"]
    return round(sum(scores[k] for k in metric_keys) / len(metric_keys), 2)


def evaluate_response(question: str, response: str, judge_type: str = "mock_llm"):
    if judge_type == "mock_llm":
        result = evaluate_with_llm(question, response)

    else:
        raise ValueError(f"Unsupported judge_type: {judge_type}")

    if "overall_score" not in result or result["overall_score"] is None:
        result["overall_score"] = compute_overall_score(result)

    result["rubric_used"] = list(RUBRIC.keys())

    return result