from kb.tools import KnowledgeTools


def test_search_returns_fragments_with_sources(tools):
    result = tools.search_knowledge("частка трафіку canary")
    assert result.startswith("<fragment")
    assert 'source="[[Canary-розгортання#' in result


def test_threshold_gives_not_found(tools):
    strict = KnowledgeTools(tools.store, tools.vault, max_distance=0.01)
    assert strict.search_knowledge("рецепт борщу").startswith("NOT_FOUND")


def test_read_note_and_errors(tools):
    assert 'path="Docker/Dockerfile.md"' in tools.read_note("Dockerfile")
    assert tools.read_note("Неіснуюча").startswith("NOT_FOUND")
    assert tools.read_note("../../.ssh/id_rsa").startswith("ERROR")
