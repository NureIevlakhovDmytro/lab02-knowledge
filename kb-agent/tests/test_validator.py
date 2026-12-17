import pytest

from agent.errors import DecisionError
from agent.validator import validate_decision


def test_valid_decisions():
    validate_decision({"action": "search_knowledge", "arguments": {"query": "canary"}})
    validate_decision({"action": "search_knowledge", "arguments": {"query": "canary", "tag": None}})
    validate_decision({"action": "read_note", "arguments": {"path": "Docker/Dockerfile.md"}})


@pytest.mark.parametrize("decision", [
    {"action": "delete_note", "arguments": {"path": "Dockerfile"}},           # невідома дія
    {"action": "search_knowledge", "arguments": {}},                          # бракує аргументу
    {"action": "search_knowledge", "arguments": {"query": 42}},               # хибний тип
    {"action": "read_note", "arguments": {"path": "a.md", "mode": "write"}},  # зайвий аргумент
    {"action": "finish"},                                                     # немає arguments
])
def test_invalid_decisions(decision):
    with pytest.raises(DecisionError):
        validate_decision(decision)
