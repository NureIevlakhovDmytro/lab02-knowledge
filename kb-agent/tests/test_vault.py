import pytest

from kb.vault import iter_notes, parse_note, resolve_note_path, strip_wikilinks


def test_properties_and_links(vault):
    note = parse_note(vault, vault / "Docker" / "Dockerfile.md")
    assert note.path == "Docker/Dockerfile.md" and note.title == "Dockerfile"
    assert note.tags == ["docker", "dockerfile", "build"]
    assert note.aliases == ["Docker build instructions"]
    assert note.links == ["Багатоетапне збирання", "Безпека образу"]


def test_templates_are_skipped(vault):
    paths = [n.path for n in iter_notes(vault)]
    assert len(paths) == 6
    assert not any(p.startswith("_templates") for p in paths)


def test_strip_wikilinks():
    assert strip_wikilinks("[[A|b]], [[A#Розділ]], [[A]]") == "b, A, A"


def test_resolve_note_path(vault):
    expected = (vault / "Docker" / "Dockerfile.md").resolve()
    assert resolve_note_path(vault, "Docker/Dockerfile.md") == expected
    assert resolve_note_path(vault, "dockerfile").samefile(expected)


@pytest.mark.parametrize("path", ["../../etc/passwd", "/etc/passwd", "Docker/../../secret.md"])
def test_path_outside_vault_is_rejected(vault, path):
    with pytest.raises(ValueError):
        resolve_note_path(vault, path)
