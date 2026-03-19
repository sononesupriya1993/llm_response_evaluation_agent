import streamlit as st
import pandas as pd
import sys
import os

import sys
import os

# Get absolute path to project root
current_dir = os.path.dirname(__file__)
project_root = os.path.abspath(os.path.join(current_dir, ".."))

# Add src to path
sys.path.append(os.path.join(project_root, "src"))

from evaluator import evaluate_response

st.set_page_config(page_title="LLM Response Evaluation Agent", layout="wide")

st.title("LLM Response Evaluation Agent")
st.write("Evaluate and compare multiple AI-generated responses using a structured rubric.")

# Inputs
question = st.text_area("Enter the question", height=100)

response_a = st.text_area("Response A", height=150)
response_b = st.text_area("Response B", height=150)
response_c = st.text_area("Response C", height=150)

if st.button("Evaluate Responses"):
    responses = {
        "A": response_a,
        "B": response_b,
        "C": response_c
    }

    results = []

    for response_id, response_text in responses.items():
        if response_text.strip():
            result = evaluate_response(
                question=question,
                response=response_text,
                judge_type="mock_llm"
            )
            result["response_id"] = response_id
            result["response_text"] = response_text
            results.append(result)

    if results:
        results_df = pd.DataFrame(results)
        results_df = results_df.sort_values("overall_score", ascending=False).reset_index(drop=True)

        st.subheader("Evaluation Results")
        st.dataframe(results_df[[
            "response_id",
            "accuracy",
            "clarity",
            "completeness",
            "reasoning",
            "tone",
            "overall_score",
            "justification"
        ]])

        best = results_df.iloc[0]

        st.subheader("Best Response")
        st.success(f"Best Response: {best['response_id']} (Score: {best['overall_score']})")
        st.write(best["response_text"])

    else:
        st.warning("Please provide at least one response to evaluate.")