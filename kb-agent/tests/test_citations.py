from eval.citations import check_citations


def test_valid_and_invalid_citations():
    observations = ['<fragment source="[[Dockerfile#Кеш]]" path="Docker/Dockerfile.md">...</fragment>']
    assert check_citations("Факт [[Dockerfile#Кеш]].", observations)["grounded"]
    result = check_citations("Факт [[Dockerfile#Кеш]], вигадка [[Helm]].", observations)
    assert result["invalid"] == ["Helm"] and not result["grounded"]
    assert not check_citations("Відповідь без посилань.", observations)["grounded"]
