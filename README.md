# lab02-knowledge

Лабораторна робота № 2 з дисципліни «Штучний інтелект у програмній інженерії» (ХНУРЕ).
Варіант 5, предметна область «CI/CD і контейнеризація».

Виконав: Євлахов Дмитро Юрійович, група ПЗПІз-23-1.

Агент відповідає на питання за нотатками зі сховища Obsidian. Нотатки проіндексовано у векторній базі Chroma, кожне твердження відповіді має посилання `[[Нотатка#Розділ]]`.

| Каталог або файл | Вміст |
| --- | --- |
| `kb-agent/` | Проєкт: індексатор, пошук, агент, оцінювання, тести |
| `experiment/` | Запити A–E і відповіді трьох систем |
| `report/` | Звіт, виводи індексації, трасування і перевірки посилань |
| `KB-CARD.md` | Паспорт бази знань |

## Запуск

```bash
cd kb-agent
cp .env.example .env          # вказати OBSIDIAN_VAULT і GEMINI_API_KEY
uv run python -m kb.indexer   # побудувати або оновити індекс
uv run python -m kb.search "Як працює canary?" --tag deployment
uv run python -m eval.eval_retrieval -k 4
uv run python main.py "Як побудувати конвеєр із canary-розгортанням контейнера?"
uv run python main.py "Як працює canary?" --mode rag
uv run python -m eval.citations traces/<файл>.json
uv run pytest -v
```

Сховище нотаток подається окремим архівом. Файли `.env`, `chroma_data/` і `traces/` до репозиторію не входять.
