# src/llm_judge.py

def evaluate_with_llm(question: str, response: str, api_key=None):
    text = str(response).lower()
    word_count = len(text.split())

    scores = {
        "accuracy": 3,
        "clarity": 3,
        "completeness": 3,
        "reasoning": 3,
        "tone": 3
    }

    strong_words = [
        "interdisciplinary", "statistics", "programming", "insights",
        "patterns", "artificial intelligence", "algorithms",
        "health", "well-being", "strength", "predict"
    ]

    weak_phrases = [
        "always",
        "smarter than humans",
        "makes you tired",
        "pass time"
    ]

    if word_count > 12:
        scores["completeness"] = 4
        scores["clarity"] = 4

    if word_count > 20:
        scores["tone"] = 4
        scores["reasoning"] = 4

    if any(word in text for word in strong_words):
        scores["accuracy"] = min(scores["accuracy"] + 1, 5)
        scores["reasoning"] = min(scores["reasoning"] + 1, 5)

    if any(phrase in text for phrase in weak_phrases):
        scores["accuracy"] = 2
        scores["reasoning"] = 2
        scores["clarity"] = min(scores["clarity"], 2)

    overall_score = round(sum(scores.values()) / 5, 2)

    return {
        **scores,
        "overall_score": overall_score,
        "justification": "Mock LLM judge applied rubric-style scoring using semantic heuristics."
    }