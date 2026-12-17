# Паспорт бази знань: cicd-containers-kb

## 1. Ідентифікація
- Назва: cicd-containers-kb (сховище kb-vault)
- Версія: 1.0.0
- Дата: 17.12.2026
- Автор: Євлахов Дмитро Юрійович, група ПЗПІз-23-1, e-mail dmytro.ievlakhov@nure.ua
- Ліцензія нотаток: CC BY 4.0; ліцензія коду: MIT
- Посилання на архіви: сховище і репозиторій (ZIP) https://drive.google.com/drive/folders/16bCRlvoZ5RHpOZnVNvbY9FMZsSjnIP4d; репозиторій https://github.com/NureIevlakhovDmytro/lab02-knowledge

## 2. Призначення
- Предметна область: CI/CD і контейнеризація
- Зв'язок із кваліфікаційною роботою: варіант 5
- На які питання відповідає (3 приклади):
  - Як працює canary-розгортання і за якими показниками його продовжують?
  - Чому при кожній зміні коду заново встановлюються всі npm-пакети?
  - Якою командою повернути попередню версію в Kubernetes?
- На які питання НЕ відповідає (межі): Helm, Docker Swarm, Docker Compose, service mesh, адміністрування баз даних, інші системи CI, крім GitHub Actions; теми, не пов'язані з CI/CD.

## 3. Сховище Obsidian
| Папка | Нотаток | Основні теги |
| --- | --- | --- |
| Конвеєри | 4 | cicd, automation, ci, pipeline |
| Docker | 4 | docker, build, containers, security |
| Стратегії розгортання | 4 | deployment, canary, rollback, kubernetes |
| Артефакти й версіонування | 3 | versioning, semver, artifacts, registry |

- Усього нотаток / фрагментів: 15 / 61
- Джерела (5-10 основних): J. Humble, D. Farley «Continuous Delivery»; M. Fowler «Continuous Integration», «BlueGreenDeployment»; D. Sato «CanaryRelease»; Google SRE Workbook «Canarying Releases»; Docker Docs; Kubernetes Docs «Deployments»; GitHub Docs «Workflow syntax for GitHub Actions»; OWASP Docker Security Cheat Sheet; Semantic Versioning 2.0.0
- Дата останнього оновлення: 17.12.2026

## 4. Індекс
- Модель ембедингів / розмірність: gemini-embedding-001 / 768
- Метрика: cosine; chunk_chars: 800; top_k: 4; KB_MAX_DISTANCE: 0.37
- Режим Chroma: PersistentClient

## 5. Якість пошуку
- Контрольний набір: 14 запитів у базі, 3 поза базою
- hit@4: 1,0; MRR: 0,964; хибні прийняття: 0 з 3

## 6. Агент
- Дії: search_knowledge, read_note, finish; MAX_STEPS = 8
- Результати експерименту (правильність 0-2, середнє): one-shot 1,0 / RAG 1,4 / агент 1,8
- Обґрунтованість (частка дійсних посилань): RAG 12/12 / агент 26/26

## 7. Безпека і обмеження
- Дані, що не включаються до сховища: персональні дані, паролі, ключі API, внутрішні адреси; фрагменти нотаток надсилаються до Gemini API
- Захист від ін'єкції і виходу за межі сховища: текст нотаток повертається в тегах `<fragment>` і `<note>`, інструкція забороняє виконувати команди з нього, дій запису немає; read_note відкриває лише файли .md усередині сховища; модель ембедингів перевіряється за метаданими колекції
- Відомі обмеження: близькі теми можуть пройти поріг (запит про Docker Swarm має відстань 0,349); розділи «Пов'язані нотатки» індексуються і займають місця серед результатів; на запитах на синтез агент може обмежитися одним пошуком; перевірка посилань не порівнює зміст твердження і джерела; експеримент проведено по одному запуску на запит

## 8. Журнал змін
- 1.0.0 – перша публікація
