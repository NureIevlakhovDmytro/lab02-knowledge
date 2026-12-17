from kb.chunker import chunk_note, split_sections
from kb.vault import parse_note


def test_split_by_headings(vault):
    note = parse_note(vault, vault / "Стратегії розгортання" / "Canary-розгортання.md")
    chunks = chunk_note(note, 800)
    assert len(chunks) == 5                       # вступ і чотири розділи
    assert chunks[0].heading == "Canary-розгортання"
    assert chunks[1].heading == "Canary-розгортання > Як працює canary?"
    assert chunks[1].id == "Стратегії розгортання/Canary-розгортання.md::1"
    assert "[[" not in chunks[3].embed_text and "Теги: deployment" in chunks[3].embed_text


def test_comments_in_code_are_not_headings():
    body = "# Назва\n\n```bash\n# коментар\nls\n```\n\n## Розділ\n\nТекст."
    assert [h for h, _ in split_sections(body)] == ["Назва", "Назва > Розділ"]


def test_long_section_is_split_by_paragraphs(vault):
    note = parse_note(vault, vault / "Docker" / "Dockerfile.md")
    assert all(len(c.text) <= 300 for c in chunk_note(note, 300))
    assert len(chunk_note(note, 300)) > len(chunk_note(note, 800))
