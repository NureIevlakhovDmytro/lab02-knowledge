"""Цикл агента з базою знань без звернень до LLM: рішення задає сценарій."""

from agent.loop import run_agent


def scripted(decisions):
    queue = iter(decisions)
    return lambda goal, observations, step, max_steps: next(queue)


def test_search_read_finish(tools):
    decide = scripted([
        {"action": "search_knowledge", "arguments": {"query": "етапи конвеєра"}},
        {"action": "read_note", "arguments": {"path": "Конвеєри/Етапи конвеєра.md"}},
        {"action": "finish", "arguments": {"answer": "Commit stage, ... [[Етапи конвеєра]]"}},
    ])
    state = run_agent("З яких етапів складається конвеєр?", tools, decide=decide)
    assert state.stop_reason == "finish" and state.llm_calls == 3
    assert state.observations[0].startswith("<fragment")
    assert state.observations[1].startswith("<note")


def test_rejected_action_becomes_observation(tools):
    decide = scripted([
        {"action": "delete_note", "arguments": {"path": "Docker/Dockerfile.md"}},
        {"action": "finish", "arguments": {"answer": "ok"}},
    ])
    state = run_agent("Тест", tools, decide=decide)
    assert state.observations[0].startswith("ERROR: unknown action")
    assert (tools.vault / "Docker" / "Dockerfile.md").exists()


def test_max_steps(tools):
    endless = lambda *a: {"action": "search_knowledge", "arguments": {"query": "Docker"}}
    state = run_agent("Цикл", tools, decide=endless, max_steps=3)
    assert state.stop_reason == "max_steps" and state.step == 3
