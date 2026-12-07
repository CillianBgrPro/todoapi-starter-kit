# Graph Report - todoapi-starter-kit  (2026-12-07)

## Corpus Check
- 27 files · ~3,180 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: .example 1, (none) 1)

## Summary
- 160 nodes · 288 edges · 15 communities (8 shown, 7 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 13 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cb3bda0b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- db.py
- test_utils.py
- tasks.py
- schemas.py
- calc
- tags.py
- test_tasks.py
- config.py
- AGENTS.md — règles pour les agents de code
- AI_LOG.md
- todoapi

## God Nodes (most connected - your core abstractions)
1. `connect()` - 10 edges
2. `create_task()` - 9 edges
3. `update_task()` - 9 edges
4. `calc()` - 9 edges
5. `get_conn()` - 8 edges
6. `Status` - 8 edges
7. `build_task()` - 8 edges
8. `list_tasks()` - 8 edges
9. `paginate()` - 8 edges
10. `parse_due_date()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `Dette connue` --references--> `calc()`  [INFERRED]
  README.md → app/services/report.py
- `override_get_conn()` --calls--> `connect()`  [EXTRACTED]
  tests/conftest.py → app/db.py
- `test_empty_list()` --calls--> `calc()`  [EXTRACTED]
  tests/test_report.py → app/services/report.py
- `test_normalize_text_removes_accents()` --calls--> `normalize_text()`  [EXTRACTED]
  tests/test_utils.py → app/utils.py
- `test_paginate_first_page()` --calls--> `paginate()`  [EXTRACTED]
  tests/test_utils.py → app/utils.py

## Import Cycles
- None detected.

## Communities (15 total, 7 thin omitted)

### Community 0 - "db.py"
Cohesion: 0.11
Nodes (8): all_tasks(), connect(), get_conn(), init_db(), health(), get_stats(), client(), override_get_conn()

### Community 1 - "test_utils.py"
Cohesion: 0.15
Nodes (11): seed(), normalize_text(), now_iso(), paginate(), parse_due_date(), test_normalize_text_removes_accents(), test_paginate_first_page(), test_paginate_last_page() (+3 more)

### Community 2 - "tasks.py"
Cohesion: 0.20
Nodes (9): build_task(), create_task(), delete_task(), get_or_create_tag(), get_task(), get_task_row(), list_tasks(), update_task() (+1 more)

### Community 3 - "schemas.py"
Cohesion: 0.22
Nodes (9): Priority, Status, Tag, TagCreate, TagUpdate, Task, TaskCreate, TaskPage (+1 more)

### Community 4 - "calc"
Cohesion: 0.18
Nodes (12): calc(), API, Dette connue, Démarrer le projet (procédure actuelle), Installation, Organisation du code, TodoAPI — Starter Kit, task() (+4 more)

### Community 5 - "tags.py"
Cohesion: 0.28
Nodes (7): create_tag(), delete_tag(), get_tag(), get_tag_row(), list_tags(), tag_to_dict(), update_tag()

### Community 6 - "test_tasks.py"
Cohesion: 0.31
Nodes (8): create(), test_create_task(), test_create_task_with_french_date(), test_delete_task_hides_it(), test_filter_by_status(), test_list_tasks_is_paginated(), test_search_in_title(), test_update_task()

### Community 8 - "AGENTS.md — règles pour les agents de code"
Cohesion: 0.25
Nodes (7): AGENTS.md — règles pour les agents de code, Avant d'écrire du code, Commandes, Conventions, Interdits, Projet, Vérification

## Knowledge Gaps
- **1 isolated node(s):** `todoapi`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 67 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `calc()` connect `calc` to `db.py`?**
  _High betweenness centrality (0.116) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `update_task()` (e.g. with `Status` and `TaskUpdate`) actually correct?**
  _`update_task()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `todoapi` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `db.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11083743842364532 - nodes in this community are weakly interconnected._
- **Why does `get_conn()` connect `db.py` to `tasks.py`, `tags.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Should `test_utils.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14624505928853754 - nodes in this community are weakly interconnected._