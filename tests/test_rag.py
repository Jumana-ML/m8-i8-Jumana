"""Learner-written tests for the RAG pipeline.

Replace each `pytest.fail("Not implemented...")` body with a real test that
uses `assert` statements. The autograder includes an AST meta-check
(test_learner_tests_complete) that verifies (a) at least 3 test functions
exist, (b) each has at least 1 ast.Assert node, and (c) no `pass` body and
no `pytest.fail("Not implemented")` placeholder remain.

Hint: import the functions you want to test from rag_service. The Weaviate
service must be running locally (the autograder workflow brings it up; for
local runs, `docker run` Weaviate first and `python ingest.py`).
"""

import pytest
from rag_service import retrieve, build_prompt, groundedness_score

def test_retrieve_returns_k_or_fewer():
    """retrieve(query, k=N) should return at most N items, each a dict."""
    k = 5
    results = retrieve("refactor long functions", k=k)
    assert isinstance(results, list)
    assert len(results) <= k
    if len(results) > 0:
        assert "doc_id" in results[0]
        assert "title" in results[0]
        assert "answer_text" in results[0]

def test_build_prompt_includes_context():
    """build_prompt(query, contexts) should include required components."""
    query = "How to use RAG?"
    contexts = [{"title": "Doc A", "answer_text": "Answer A"}]
    prompt = build_prompt(query, contexts)
    assert "Answer the question using only the context" in prompt
    assert "[1] Doc A: Answer A" in prompt
    assert f"Question: {query}" in prompt
    assert "Answer:" in prompt

def test_groundedness_zero_for_unrelated_answer():
    """groundedness_score(unrelated_answer, contexts) should be ~ 0.0."""
    contexts = [{"answer_text": "The apple is a red fruit."}]
    score = groundedness_score("xyzzy quux plugh", contexts)
    assert isinstance(score, float)
    assert score <= 0.1