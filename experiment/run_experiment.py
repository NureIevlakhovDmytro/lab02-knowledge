"""Експеримент: 5 запитів A-E у трьох режимах, сирі відповіді в experiment/<режим>/.

Запуск з каталогу kb-agent: uv run python ../experiment/run_experiment.py"""

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, ".")

from agent.loop import run_agent
from baseline import one_shot_answer, rag_answer
from eval.citations import check_citations
from kb.tools import build_tools

OUT = Path(__file__).parent


def save(mode: str, case: dict, result: dict) -> None:
    payload = {"id": case["id"], "query": case["query"], "mode": mode, **result}
    (OUT / mode / f"{case['id']}.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(case["id"], mode, "LLM:", result["llm_calls"], "embed:", result["embedding_calls"],
          "time:", result["seconds"], "citations:", result["citations"], flush=True)


def main() -> None:
    for case in json.loads((OUT / "queries.json").read_text(encoding="utf-8")):
        query = case["query"]

        started = time.perf_counter()
        answer = one_shot_answer(query)
        save("oneshot", case, {
            "llm_calls": 1, "embedding_calls": 0,
            "seconds": round(time.perf_counter() - started, 2),
            "citations": check_citations(answer, []), "answer": answer})

        tools = build_tools()
        started = time.perf_counter()
        answer = rag_answer(query, tools)
        seconds = round(time.perf_counter() - started, 2)
        calls = tools.store.embedder.calls
        fragments = tools.search_knowledge(query)          # ті самі фрагменти, що були в промпті
        save("rag", case, {
            "llm_calls": 1, "embedding_calls": calls, "seconds": seconds,
            "citations": check_citations(answer, [fragments]),
            "answer": answer, "fragments": fragments})

        tools = build_tools()
        started = time.perf_counter()
        state = run_agent(query, tools)
        seconds = round(time.perf_counter() - started, 2)
        observations = [r["observation"] for r in state.trace if r["observation"]]
        save("agent", case, {
            "llm_calls": state.llm_calls, "embedding_calls": tools.store.embedder.calls,
            "seconds": seconds, "stop_reason": state.stop_reason,
            "citations": check_citations(state.final_answer, observations),
            "answer": state.final_answer, "trace": state.trace})


if __name__ == "__main__":
    main()
