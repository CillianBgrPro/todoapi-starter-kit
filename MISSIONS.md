# Missions de l'après-midi

Cet après-midi, en binôme, vous appliquez sur ce Starter Kit tout ce qui a été montré le matin. Chaque étape se termine par une **vérification** : ne passez à la suivante que lorsqu'elle est réussie.

Sous chaque étape, deux menus s'ouvrent d'un clic si vous êtes bloqués :

- **Astuce** : une piste, pas la réponse. Essayez d'abord sans.
- **Correction** : la solution complète. Ouvrez-la seulement après l'astuce, et ne la recopiez pas sans la comprendre : le relecteur doit pouvoir expliquer chaque ligne commitée.

> Pour lire ce fichier mis en forme dans VS Code : Ctrl+Shift+V (aperçu Markdown).

## Règles de l'après-midi

| Horaire | Étape | IA |
| --- | --- | --- |
| 13h30 – 13h45 | Avant de commencer | Non |
| 13h45 – 14h45 | Mission 1 : booster son IDE | Non |
| 14h45 – 15h15 | Mission 2 : déboguer | Non |
| 15h15 – 15h30 | Pause | |
| 15h30 – 16h30 | Mission 3 : travailler proprement avec un agent | Oui |
| 16h30 – 17h00 | Bilan | |

- **Pilote et relecteur.** Le pilote tient le clavier, le relecteur vérifie chaque modification et note dans `AI_LOG.md`. Échangez les rôles à chaque mission.
- **Une étape à la fois.** En retard sur l'horaire ? Passez à la mission suivante à l'heure prévue et revenez plus tard sur l'étape manquée.
- **Sans IA pour les missions 1 et 2.** L'assistant reste fermé jusqu'à 15h30 : ces missions entraînent vos réflexes d'outils.
- **Commitez à chaque étape réussie**, avec un message qui dit ce qui a été fait.
- **Bloqués plus de 20 minutes ?** Ouvrez l'astuce, puis expliquez le problème à voix haute à votre binôme, au binôme voisin, puis au formateur quand il passe.

---

## 13h30 · Avant de commencer (15 min)

- [ ] **Installer et tester le Starter Kit** sur la machine du pilote, si ce n'est pas déjà fait :

  ```bash
  uv venv --python 3.12
  uv pip install -r requirements-dev.txt
  source .venv/bin/activate        # Windows : .venv\Scripts\activate
  pytest -q
  ```

  Sans uv : `python -m venv .venv`, puis `pip install -r requirements-dev.txt`.

- [ ] **Préparer VS Code** : extension Python de Microsoft installée, interpréteur `.venv` sélectionné.
- [ ] **Créer sa branche de travail**, pour garder `main` intacte : `git switch -c missions-<vos-noms>`.
- [ ] **Se répartir les rôles de la mission 1.**
  - **Le pilote** tient le clavier : toutes les manipulations se font sur sa machine.
  - **Le relecteur** lit les consignes à voix haute, vérifie chaque modification avant le commit et tient `AI_LOG.md`.
  - Les rôles s'inversent au début de chaque mission : à 14h45, puis à 15h30.
- [ ] **Préparer `AI_LOG.md`**, le journal d'usage IA déjà présent à la racine du projet.
  - Remplacez `TODO` dans le titre par vos deux prénoms.
  - Remplissez la section `## Notes` au fil de l'après-midi : hypothèses de la mission 2, revue de la mission 3.
  - Laissez les 5 questions vides : elles se remplissent au bilan, à 16h30.
  - Commitez : `git commit -am "Binôme : <vos prénoms>"`.

**Vérification.** `pytest -q` affiche **24 passed** et `git branch` montre votre branche, `main` et `ai-slop`.

<details>
<summary>Astuce</summary>

- **`uv` introuvable ?** Fermez puis rouvrez le terminal après l'installation de uv, ou utilisez la méthode sans uv.
- **Windows refuse d'activer le `.venv` ?** Dans PowerShell : `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, puis relancez `.venv\Scripts\activate`.
- **Choisir l'interpréteur :** Ctrl+Shift+P, « Python: Select Interpreter », puis celui dont le chemin contient `.venv`. Le nom s'affiche ensuite en bas à droite de VS Code.
- **Ouvrez le dossier du projet lui-même** (File → Open Folder → `todoapi-starter-kit`), pas le dossier qui le contient : sinon VS Code ne trouve ni `.vscode/` (tâches, snippets, debug) ni le `.venv`.
- **Sous WSL**, dézippez le kit directement dans WSL (`unzip`) plutôt que de le copier depuis Windows : la copie crée des fichiers `…:Zone.Identifier` inutiles.
- **`ai-slop` absente de `git branch` ?** Vérifiez que vous êtes dans le dossier dézippé, celui qui contient le dossier caché `.git`.

</details>

---

## 13h45 · Mission 1 : booster son IDE (1h, sans IA)

Gardez [RACCOURCIS.md](RACCOURCIS.md) ouvert dans un onglet à côté (Ctrl+K V pour l'aperçu à côté) : tous les raccourcis de cette mission y sont.

### Étape 1 · Refactoring sans souris (15 min, fin visée 14h00)

La fonction `calc` de `app/services/report.py` calcule les statistiques renvoyées par `GET /stats`. Elle fonctionne (ses 5 tests sont verts), mais elle est difficile à lire : des variables nommées `d`, `x`, `n`, `n1`, `n2`, `p`, `p2`, `o`, `r`, et deux blocs `if/elif/else` presque identiques qui comptent les tâches par priorité. Objectif : la rendre lisible sans changer son comportement, et sans toucher la souris.

- [ ] **Renommer avec F2.** Commencez par `calc` → `build_report`, et vérifiez que `app/routers/stats.py` et `tests/test_report.py` ont suivi. Puis les variables : `d` → `tasks`, `x` → `today`, `n` → `done`, `n1` → `in_progress`, `n2` → `todo`, `p` → `open_by_priority`, `p2` → `done_by_priority`, `o` → `overdue`, `r` → `completion_rate`.
- [ ] **Extraire le bloc dupliqué** dans une fonction `count_priority`, puis remplacer l'autre bloc par un appel à cette fonction.
- [ ] **Simplifier les compteurs.** `n = n + 1` devient `n += 1`, et les lignes `res["…"] = …` de la fin deviennent un seul `return { … }`.
- [ ] **Compter les clics.** Le relecteur note dans `AI_LOG.md` combien de fois le pilote a touché la souris. Objectif : zéro.

**Vérification.** `pytest -q` reste vert après **chaque** modification, pas seulement à la fin.

<details>
<summary>Astuce : renommer</summary>

- Curseur sur le nom, **F2**, nouveau nom, Entrée. F2 est « Renommer le symbole » : il comprend le code et modifie aussi les autres fichiers.
- **Pas Ctrl+F2** (« Modifier toutes les occurrences ») : il remplace le texte partout, jusque dans la docstring « Calcul du rapport ».
- F2 ne propose rien ? Vérifiez l'extension Python et l'interpréteur `.venv`. Sur un portable, F2 change la luminosité ? Faites **Fn+F2**.
- Le commentaire `# d : liste des tâches…` ne suit pas : F2 ne touche pas aux commentaires, mettez-le à jour à la main.

</details>

<details>
<summary>Astuce : extraire</summary>

- Sélectionnez au clavier le premier bloc `if t["priority"] == "high": … else: …` (Shift + flèches), puis **Ctrl+Shift+R** → « Extract Method ».
- La fonction obtenue reçoit le dictionnaire à remplir et la tâche. Les tâches **terminées** se comptent dans `p2`, les tâches **ouvertes** dans `p` : vérifiez que les deux appels ne remplissent pas le même dictionnaire.
- Un test passe au rouge juste après l'extraction ? Lisez son nom : il indique quel dictionnaire est faux.

</details>

<details>
<summary>Astuce : simplifier sans tout retaper</summary>

- **Les `x = x + 1` en une fois :** Ctrl+H, activez les expressions régulières (Alt+R), cherchez `(\S+) = \1 \+ 1`, remplacez par `$1 += 1`. Vérifiez le nombre de correspondances, puis Ctrl+Alt+Entrée.
- **Les lignes `res[…]` en une fois :** sélectionnez `res[` sur la première ligne, puis **Ctrl+D** autant de fois qu'il y a de lignes : un curseur par ligne. Supprimez, sélectionnez `] = ` de la même façon et tapez `: `, puis Fin et `,`. Il ne reste qu'à entourer le tout de `return {` et `}`.
- Faites les compteurs avant les lignes `res[…]` : sinon `] = ` attrape aussi les lignes de `count_priority`.

</details>

<details>
<summary>Correction</summary>

`app/services/report.py` une fois les trois étapes faites. Le comportement est identique : les 5 tests de `tests/test_report.py` passent sans modification, à part le nom `build_report` que F2 a changé tout seul (ainsi que dans `app/routers/stats.py`).

```python
"""Calcul du rapport de statistiques des tâches."""

import datetime


def count_priority(counts, task):
    """Ajoute une tâche au compteur de sa priorité (priorité inconnue : low)."""
    priority = task["priority"] if task["priority"] in counts else "low"
    counts[priority] += 1


def build_report(tasks, today=None):
    """Statistiques des tâches ; today au format AAAA-MM-JJ (aujourd'hui par défaut)."""
    if today is None:
        today = datetime.date.today().isoformat()
    done = in_progress = todo = overdue = 0
    open_by_priority = {"low": 0, "medium": 0, "high": 0}
    done_by_priority = {"low": 0, "medium": 0, "high": 0}
    for task in tasks:
        if task["status"] == "done":
            done += 1
            count_priority(done_by_priority, task)
        else:
            if task["status"] == "in_progress":
                in_progress += 1
            else:
                todo += 1
            count_priority(open_by_priority, task)
            if task["due_date"] is not None and task["due_date"] < today:
                overdue += 1
    total = done + in_progress + todo
    completion_rate = round(done * 100 / total, 1) if total > 0 else 0.0
    return {
        "total": total,
        "done": done,
        "in_progress": in_progress,
        "todo": todo,
        "completion_rate": completion_rate,
        "open_by_priority": open_by_priority,
        "done_by_priority": done_by_priority,
        "overdue": overdue,
    }
```

Les deux points à vérifier : `done_by_priority` pour les tâches terminées, `open_by_priority` pour les autres ; et le commentaire `# d : liste des tâches…` supprimé ou mis à jour.

</details>

### Étape 2 · Un script pour la tâche manuelle (20 min, fin visée 14h20)

Le README décrit 6 commandes à taper à la main avant chaque démo (section « Démarrer le projet »).

- [ ] Écrire `scripts/reset_dev.sh` (macOS, Linux, Git Bash) ou `scripts/reset_dev.ps1` (Windows) qui les enchaîne et s'arrête à la première erreur.
- [ ] Le lancer depuis VS Code : une tâche dans `.vscode/tasks.json`, liée à un raccourci clavier.
- [ ] Bonus : un hook pre-commit qui lance Ruff et bloque le commit s'il échoue, avec l'outil `pre-commit` (déjà installé avec `requirements-dev.txt`).

**Vérification.** Une seule action depuis VS Code recrée la base, recharge les données et finit sur des tests verts. Bonus : une erreur de style volontaire fait échouer `git commit`.

<details>
<summary>Astuce : le script</summary>

- Bash : commencez par `#!/usr/bin/env bash` puis `set -euo pipefail`, qui arrête le script à la première erreur. Rendez-le exécutable : `chmod +x scripts/reset_dev.sh`.
- PowerShell : commencez par `$ErrorActionPreference = 'Stop'`.
- Pas besoin de démarrer le serveur à chaque fois : arrêtez-vous après les tests, ou ajoutez une option (`--no-server`) pour choisir.

</details>

<details>
<summary>Astuce : la tâche VS Code et le hook</summary>

- Ctrl+Shift+P → « Tasks: Configure Task » crée `.vscode/tasks.json`. Une tâche a un `label` (son nom), un `type` (`"shell"`) et une `command` : **la commande à taper dans le terminal**, ici le chemin de votre script.
- Pour la lancer : Ctrl+Shift+P → « Tasks: Run Task ». Pour lui donner un raccourci : Ctrl+Shift+P → « Preferences: Open Keyboard Shortcuts (JSON) », puis ajoutez :

  ```json
  { "key": "ctrl+alt+r", "command": "workbench.action.tasks.runTask", "args": "Reset dev" }
  ```

  où `"Reset dev"` est le `label` exact de votre tâche. Attention : `workbench.action.tasks.runTask` va dans `keybindings.json`, jamais dans `tasks.json`.
- Le hook : l'outil `pre-commit` lit un fichier `.pre-commit-config.yaml` à la racine du projet, qui liste les commandes à lancer avant chaque commit. Un hook `repo: local` avec `language: system` réutilise le Ruff de votre `.venv`. Ensuite, `pre-commit install` branche le tout dans Git ; documentation : https://pre-commit.com.

</details>

<details>
<summary>Correction</summary>

**`scripts/reset_dev.sh`** (macOS, Linux, WSL, Git Bash), à rendre exécutable avec `chmod +x scripts/reset_dev.sh` :

```bash
#!/usr/bin/env bash
# Réinitialise l'environnement de dev : base, données, lint, tests, serveur.
# Usage : scripts/reset_dev.sh [--no-server]
set -euo pipefail
cd "$(dirname "$0")/.."

rm -f todo.db
python -c "from app.db import init_db; init_db()"
python -m app.seed
ruff check .
pytest -q

if [[ "${1:-}" == "--no-server" ]]; then
    exit 0
fi
exec uvicorn app.main:app --reload
```

**`scripts/reset_dev.ps1`** (Windows PowerShell) :

```powershell
param([switch]$NoServer)
$ErrorActionPreference = 'Stop'
Set-Location (Join-Path $PSScriptRoot '..')

Remove-Item todo.db -ErrorAction Ignore
python -c "from app.db import init_db; init_db()"; if ($LASTEXITCODE) { exit 1 }
python -m app.seed;  if ($LASTEXITCODE) { exit 1 }
ruff check .;        if ($LASTEXITCODE) { exit 1 }
pytest -q;           if ($LASTEXITCODE) { exit 1 }
if (-not $NoServer) { uvicorn app.main:app --reload }
```

`$ErrorActionPreference` n'arrête que les erreurs PowerShell : pour les programmes externes (python, ruff, pytest), il faut tester `$LASTEXITCODE` après chacun.

**`.vscode/tasks.json`** :

```jsonc
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "reset dev",
            "type": "shell",
            "command": "./scripts/reset_dev.sh --no-server",
            "windows": { "command": ".\\scripts\\reset_dev.ps1 -NoServer" },
            "problemMatcher": []
        }
    ]
}
```

**Le raccourci**, dans `keybindings.json` (Ctrl+Shift+P → « Preferences: Open Keyboard Shortcuts (JSON) ») :

```jsonc
{ "key": "ctrl+alt+r", "command": "workbench.action.tasks.runTask", "args": "reset dev" }
```

**Bonus, le hook**, avec l'outil `pre-commit`. Créez `.pre-commit-config.yaml` à la racine du projet :

```yaml
repos:
  - repo: local
    hooks:
      - id: ruff-check
        name: ruff check
        entry: ruff check --fix
        language: system
        types: [python]
      - id: ruff-format
        name: ruff format
        entry: ruff format
        language: system
        types: [python]
```

Puis branchez-le dans Git, une seule fois :

```bash
pre-commit install
```

À chaque `git commit`, Ruff vérifie et formate les fichiers Python modifiés. S'il a corrigé quelque chose, le commit est bloqué : refaites `git add`, puis `git commit`. `pre-commit run --all-files` lance les vérifications sur tout le projet.

Si le commit échoue avec « Executable `ruff` not found », Git ne voit pas votre `.venv` : commitez depuis un terminal où le `.venv` est activé.

Pour tester : ajoutez un `import os` inutile dans un fichier, tentez un `git commit` : il doit être refusé, et Ruff a déjà retiré l'import.

</details>

### Étape 3 · Snippets et génération (25 min, fin visée 14h45)

Deux façons d'arrêter de retaper le même code :

- un **snippet** écrit un petit bloc pendant que vous tapez : un mot-clé, Tab, et le bloc apparaît avec des trous à remplir ;
- un **générateur** écrit des fichiers entiers d'un coup, à partir d'un modèle à trous (un template Jinja2) et de quelques valeurs. C'est le publipostage de Word appliqué au code.

#### Partie A · Deux snippets (10 min, fin visée 14h30)

- [ ] **Créer le fichier.** Ctrl+Shift+P → « Snippets: Configure Snippets » → « New Snippets file for 'todoapi-starter-kit'… » (en français : « Nouveau fichier d'extraits de code pour… ») → nommez-le `todoapi`. VS Code crée `.vscode/todoapi.code-snippets`.
- [ ] **Coller le premier snippet.** Remplacez tout le contenu du fichier par :

  ```jsonc
  {
    "Test de route pytest": {
      "scope": "python",
      "prefix": "ttest",
      "body": [
        "def test_${1:description}(client):",
        "    response = client.${2|get,post,patch,delete|}(\"/${3:tasks}\")",
        "    assert response.status_code == ${4:200}",
        "    $0"
      ]
    }
  }
  ```

  Lisez-le avant d'enregistrer : `prefix` est le mot-clé à taper, `body` les lignes à écrire, `${1:description}` le premier trou (avec son texte par défaut), `${2|get,post,patch,delete|}` un trou à choisir dans une liste, `$0` la position finale du curseur. Les `\"` sont des guillemets à l'intérieur d'une chaîne JSON.
- [ ] **Tester.** Tout en bas de `tests/test_tags.py`, tapez `ttest` puis Tab. Remplissez le premier trou, Tab pour passer au suivant, et ainsi de suite.
- [ ] **Écrire le second snippet vous-même** : `troute`, qui écrit une route FastAPI. Ajoutez une virgule après l'accolade qui ferme `"Test de route pytest"`, puis une entrée sur le même modèle. Le résultat à obtenir, une fois déplié :

  ```python
  @router.get("/", response_model=Task)
  def nom_de_la_route(conn: sqlite3.Connection = Depends(get_conn)):
      """Description de la route."""
  ```

  Cinq trous : la méthode (`get`, `post`, `patch`, `delete`), le chemin, le modèle de réponse, le nom de la fonction et la description.

**Vérification.** `ttest` et `troute` se déplient avec Tab, et Tab fait passer de trou en trou. Supprimez ensuite les tests d'essai ajoutés dans `tests/test_tags.py`.

<details>
<summary>Astuce : les snippets</summary>

- **Le snippet ne se déclenche pas ?** Testez d'abord Ctrl+Shift+P → « Snippets: Insert Snippet » :
  - s'il n'apparaît pas dans la liste, VS Code ne voit pas le fichier : il doit être dans `.vscode/` à la racine du dossier ouvert, avec l'extension exacte `.code-snippets`, et le fichier en cours doit être en mode Python (en bas à droite) ;
  - s'il apparaît, c'est le déclenchement : choisissez-le dans la liste de suggestions (Entrée), ou ouvrez la liste avec Ctrl+Espace. Le réglage `"editor.tabCompletion": "on"` du projet permet aussi préfixe + Tab.
- **VS Code souligne le fichier en rouge ?** C'est presque toujours une virgule : une virgule entre deux entrées, entre deux lignes de `body`, mais jamais après la dernière.
- **La docstring de `troute`** contient trois guillemets : dans une chaîne JSON, chacun s'écrit `\"`, soit `\"\"\"`.
- Les trous se numérotent dans l'ordre où Tab doit les parcourir : `${1:…}`, `${2:…}`, etc.

</details>

<details>
<summary>Correction : les snippets</summary>

Le fichier `.vscode/todoapi.code-snippets` complet :

```jsonc
{
  "Test de route pytest": {
    "scope": "python",
    "prefix": "ttest",
    "body": [
      "def test_${1:description}(client):",
      "    response = client.${2|get,post,patch,delete|}(\"/${3:tasks}\")",
      "    assert response.status_code == ${4:200}",
      "    $0"
    ]
  },
  "Route FastAPI": {
    "scope": "python",
    "prefix": "troute",
    "body": [
      "@router.${1|get,post,patch,delete|}(\"${2:/}\", response_model=${3:Task})",
      "def ${4:nom_de_la_route}(conn: sqlite3.Connection = Depends(get_conn)):",
      "    \"\"\"${5:Description de la route.}\"\"\"",
      "    $0"
    ]
  }
}
```

</details>

#### Partie B · Un générateur Jinja2 (15 min, fin visée 14h45)

Objectif : créer l'entité `projects` (un nom et une couleur, comme `tags`) avec une seule commande. Le générateur est fourni à moitié écrit dans le dossier `generation/` :

| Fichier | État |
| --- | --- |
| `generation/templates/router.py.j2` | Fourni : le routeur de `tags`, où `tag` est devenu `{{ name }}`, `tags` `{{ plural }}` et `Tag` `{{ Name }}` |
| `generation/templates/test.py.j2` | Fourni : les tests de `tags`, transformés de la même façon |
| `generation/templates/table.sql.j2` | Fourni : la création de la table SQL |
| `generation/templates/schemas.py.j2` | **À créer** |
| `generation/generate.py` | **À compléter** : deux `TODO` |

- [ ] **Lire un template.** Ouvrez `generation/templates/router.py.j2` et, à côté (Ctrl+\), `app/routers/tags.py`. Repérez les trous `{{ name }}`, `{{ plural }}` et `{{ Name }}` : c'est le même code, avec des trous à la place du mot « tag ».
- [ ] **Essayer Jinja2 en 30 secondes**, dans le terminal :

  ```bash
  python -c "from jinja2 import Template; print(Template('Bonjour {{ prenom }} !').render(prenom='Ada'))"
  ```

  `Template(...)` prépare le modèle, `.render(prenom='Ada')` remplit le trou `{{ prenom }}`. C'est tout Jinja2.
- [ ] **Créer `generation/templates/schemas.py.j2`.** Copiez les trois classes `TagCreate`, `TagUpdate` et `Tag` de `app/schemas.py` dans ce nouveau fichier, en laissant deux lignes vides tout en haut (le contenu sera ajouté à la fin de `app/schemas.py`). Puis Ctrl+H, activez « Respecter la casse » (Alt+C), et remplacez `Tag` par `{{ Name }}` (Remplacer tout).
- [ ] **Compléter le `TODO 1`** dans `generation/generate.py` : la fonction `render` doit renvoyer `text` rempli avec le dictionnaire `values`. C'est la même ligne que votre essai, avec `**values` à la place de `prenom='Ada'`.
- [ ] **Compléter le `TODO 2`** : écrire le contenu `tests` dans `tests/test_{plural}.py`, en vous inspirant de la ligne juste au-dessus.
- [ ] **Lancer le générateur**, depuis la racine du projet :

  ```bash
  python generation/generate.py project projects Project
  ruff format .
  pytest -q
  ```

- [ ] **Commiter** les templates et le script, pas seulement le code généré.

**Vérification.** Le script affiche 2 fichiers créés et 3 modifiés, `pytest -q` affiche **28 passed** (les 4 nouveaux tests de `projects`), et `GET /projects` répond dans http://127.0.0.1:8000/docs.

<details>
<summary>Astuce : le générateur</summary>

- **`**values`** déplie un dictionnaire en arguments nommés : `render(**{"name": "project", "plural": "projects"})` revient à écrire `render(name="project", plural="projects")`.
- **« Template manquant »** : le fichier `schemas.py.j2` n'existe pas, est mal nommé, ou n'est pas dans `generation/templates/`.
- **`NotImplementedError: TODO 1`** : la ligne `raise NotImplementedError(...)` est encore là. Remplacez-la par votre `return`.
- **Erreur Jinja2 `expected token…`** : une accolade de trop colle à un `{{`. Jinja2 lit `{{` et `}}` comme les bords d'un trou, et il confond les accolades Python ou FastAPI avec les siennes. C'est pour ça que le routeur utilise `{{ id_path }}` : le script fabrique `{project_id}` lui-même.
- **« … existe déjà »** : le script n'écrase jamais un fichier. Pour recommencer à zéro, supprimez ce qu'il a généré : `git restore app && git clean -fd app tests` (vos templates, dans `generation/`, ne sont pas touchés ; les fichiers non commités de `app/` et `tests/` le sont).

</details>

<details>
<summary>Correction : le générateur</summary>

**`generation/templates/schemas.py.j2`** (avec les deux lignes vides au début) :

```python


class {{ Name }}Create(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    color: str = "#888888"


class {{ Name }}Update(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=50)
    color: str | None = None


class {{ Name }}(BaseModel):
    id: int
    name: str
    color: str
```

**`TODO 1`**, dans `render` :

```python
    return Template(text).render(**values)
```

**`TODO 2`**, dans `main`, sous la ligne qui écrit le routeur :

```python
    write_new_file(ROOT / "tests" / f"test_{plural}.py", tests)
```

Le générateur affiche alors :

```text
créé    : app/routers/projects.py
créé    : tests/test_projects.py
modifié : app/schemas.py
modifié : app/db.py
modifié : app/main.py
Terminé. Lancez maintenant : ruff format . && pytest -q
```

Pour aller plus loin, `corrections/generation/` contient un générateur plus complet, qui accepte des champs différents de ceux de `tags` (par exemple une description).

</details>

---

## 14h45 · Mission 2 : déboguer (30 min, sans IA)

Deux bugs ont été signalés par des utilisateurs : vous n'avez que leur symptôme. Préparez les données avec votre script de la mission 1, lancez l'API en mode debug (configuration « TodoAPI (uvicorn) » de VS Code, F5), puis reproduisez chaque symptôme dans http://127.0.0.1:8000/docs.

| Bug | Symptôme | Technique à utiliser |
| --- | --- | --- |
| A | `POST /tasks` avec `{"title": "Test", "due_date": "2026-03-15"}` renvoie `"due_date": null` | Point d'arrêt sur exception levée |
| B | `GET /tasks` affiche la même liste de tags pour toutes les tâches, et elle grossit à chaque appel | Logpoint, sans ajouter de `print` |

Pour chaque bug, dans l'ordre :

- [ ] Reproduire le symptôme.
- [ ] Écrire une hypothèse dans les notes de `AI_LOG.md` **avant** d'ouvrir le debugger.
- [ ] La vérifier avec la technique indiquée, et noter la cause réelle.
- [ ] Écrire un test qui échoue (inspirez-vous de `tests/test_tasks.py`).
- [ ] Corriger, puis relancer toute la suite.

**Vérification.** Chaque nouveau test a été vu rouge avant la correction, et `pytest -q` est vert après. Une date au format `15/03/2026` doit toujours fonctionner.

<details>
<summary>Astuce : bug A</summary>

- Dans le panneau **Run and Debug**, section **Breakpoints**, cochez « Raised Exceptions », puis renvoyez la requête depuis `/docs`.
- Le debugger s'arrête sur une exception : lisez son message dans le panneau **Variables** ou au survol, et regardez la fonction où elle a été levée. Pourquoi l'API ne la signale-t-elle pas ?
- Le debugger s'arrête ailleurs, sur une exception sans rapport ? F5 pour continuer jusqu'à la bonne.

</details>

<details>
<summary>Astuce : bug B</summary>

- Clic droit dans la marge, à gauche d'un numéro de ligne → **Add Logpoint**, puis un message avec des expressions entre accolades, par exemple `tâche {row["id"]} : {len(tags)} tags`. Le résultat s'affiche dans la **Debug Console**.
- Placez le logpoint dans la fonction qui construit la réponse d'une tâche, là où les tags sont ajoutés. Appelez `GET /tasks` deux fois : le compteur repart-il de zéro pour chaque tâche ?
- Si non, regardez la signature de la fonction : d'où vient la liste `tags` ?

</details>

<details>
<summary>Astuce : écrire le test</summary>

- Dans `tests/test_tasks.py`, la fonction `create(client, **fields)` crée une tâche via l'API : `create(client, due_date="2026-03-15")` reproduit le bug A en une ligne.
- Pour le bug B, créez deux tâches, appelez `GET /tasks` deux fois, et vérifiez que la liste de tags de chaque tâche n'a pas grossi.

</details>

<details>
<summary>Correction : bug A</summary>

**Cause.** `parse_due_date` dans `app/utils.py` n'accepte que le format français `%d/%m/%Y`. Avec `2026-03-15`, `strptime` lève une `ValueError`… que le `except ValueError: return None` avale en silence : la date disparaît sans erreur.

**Correction**, dans `app/utils.py` : accepter les deux formats, et ne plus cacher une date invalide.

```python
def parse_due_date(value: str | None) -> str | None:
    """Convertit une date d'échéance saisie en date ISO (AAAA-MM-JJ)."""
    if not value:
        return None
    for date_format in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(value, date_format).date().isoformat()
        except ValueError:
            continue
    raise ValueError(f"Date d'échéance invalide : {value!r}")
```

Pour qu'une date invalide renvoie une erreur 422 plutôt qu'une erreur 500, ajoutez dans `app/routers/tasks.py` (`HTTPException` y est déjà importé) :

```python
def due_date_or_422(value: str | None) -> str | None:
    try:
        return parse_due_date(value)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
```

puis remplacez les deux appels `parse_due_date(...)` de `create_task` et `update_task` par `due_date_or_422(...)`.

**Test**, dans `tests/test_tasks.py` :

```python
def test_create_task_with_iso_date(client):
    task = create(client, due_date="2026-03-15")
    assert task["due_date"] == "2026-03-15"
```

</details>

<details>
<summary>Correction : bug B</summary>

**Cause.** `build_task` dans `app/routers/tasks.py` est déclarée avec `tags=[]`. En Python, la valeur par défaut d'un argument est créée **une seule fois**, à la définition de la fonction : chaque appel ajoute ses tags dans la même liste, partagée par toutes les tâches et toutes les requêtes. Le logpoint le montre : le compteur ne repart jamais de zéro.

**Correction** : retirer l'argument et créer la liste dans le corps de la fonction.

```python
def build_task(conn: sqlite3.Connection, row: sqlite3.Row) -> dict:
    """Construit la représentation API d'une tâche, avec ses tags."""
    tags = []
    for tag_row in conn.execute(
        ...
```

**Test**, dans `tests/test_tasks.py` :

```python
def test_tags_do_not_leak_between_tasks(client):
    first = create(client, tags=["urgent"])
    create(client, tags=["cours"])
    client.get("/tasks")
    assert client.get(f"/tasks/{first['id']}").json()["tags"] == ["urgent"]
```

</details>

---

## 15h30 · Mission 3 : travailler proprement avec un agent (1h)

L'assistant est autorisé à partir de maintenant. Le relecteur garde la main sur ce qui est commité : rien n'entre dans le dépôt qu'il ne sache expliquer.

### Étape 1 · Préparer le terrain (15 min, fin visée 15h45)

- [ ] Compléter `AGENTS.md` : commandes de la mission 1 (script, tests, lint), conventions, interdits. Si votre assistant lit un autre fichier (`CLAUDE.md`, `.github/copilot-instructions.md`), copiez-y le contenu ou faites-y référence.
- [ ] Trouver le faux secret caché dans le code et le retirer.
- [ ] Empêcher qu'un futur fichier `.env` soit commité, et vérifier le fichier d'exclusion de votre assistant.

**Vérification.** `git check-ignore .env` affiche `.env`, et aucun mot de passe ne reste dans le code.

<details>
<summary>Astuce</summary>

- `AGENTS.md` : chaque `TODO` attend une ligne courte et concrète. Reprenez les commandes exactes de votre script de la mission 1.
- Le faux secret : Ctrl+Shift+F, cherchez `password`, `secret` ou `token` dans `app/`. Un secret n'a rien à faire comme valeur par défaut dans le code : il se lit depuis l'environnement.
- `.env` : une ligne dans `.gitignore` suffit. `git check-ignore .env` vérifie la règle même si le fichier n'existe pas encore.

</details>

<details>
<summary>Correction</summary>

**Exemple d'`AGENTS.md` complété** (à adapter à vos scripts) :

```markdown
# AGENTS.md — règles pour les agents de code

## Projet
API de gestion de tâches en Python 3.11 / FastAPI, base SQLite.

## Commandes
- Installer : uv pip install -r requirements-dev.txt
- Réinitialiser et tester : ./scripts/reset_dev.sh --no-server
- Lancer les tests : pytest -q
- Vérifier le style : ruff check . && ruff format --check .
- Démarrer le serveur : uvicorn app.main:app --reload

## Conventions
- Code et noms en anglais, messages et commentaires en français.
- Routes dans app/routers/, schémas dans app/schemas.py, un test par route dans tests/.

## Avant d'écrire du code
- Réutiliser l'existant, en particulier app/utils.py (paginate, normalize_text, parse_due_date).
- Aucune nouvelle dépendance sans demande explicite.

## Interdits
- Ne jamais lire ni modifier .env.
- Ne jamais modifier un test existant pour le faire passer.

## Vérification
- Avant de dire que c'est terminé : pytest -q et ruff check . passent.
```

**Le faux secret** est dans `app/config.py` : le mot de passe SMTP `"Coda-Smtp-2026!"` sert de valeur par défaut. Il suffit de le retirer, la valeur viendra de l'environnement :

```python
    smtp_password: str = os.getenv("NOTIFY_SMTP_PASSWORD", "")
```

Un vrai secret commité doit en plus être changé : il reste lisible dans l'historique Git.

**`.env`** : ajoutez cette ligne à `.gitignore`, puis vérifiez avec `git check-ignore .env` :

```gitignore
.env
```

</details>

### Étape 2 · Relire un diff généré (10 min, fin visée 15h55)

La branche `ai-slop` contient un export CSV écrit par une IA sans règles. Relisez-le **sans IA** :

```bash
git diff main...ai-slop
```

- [ ] Trouver les 2 bugs et la dépendance inutile ; utilisez aussi la vue diff de VS Code.
- [ ] Les noter dans `AI_LOG.md`, puis voter sur Slido.

<details>
<summary>Astuce</summary>

- **La dépendance :** quel fichier de dépendances a changé ? La bibliothèque standard de Python sait-elle déjà écrire du CSV ?
- **Bug 1 :** comparez le calcul de pagination de l'export avec la fonction `paginate` de `app/utils.py`. Les pages commencent-elles à 0 ou à 1 dans le reste de l'API ?
- **Bug 2 :** comparez la requête SQL de l'export avec celle de `GET /tasks`. Une tâche supprimée apparaît-elle dans l'export ?
- Vue diff dans VS Code : panneau **Source Control**, ou l'extension GitLens pour comparer deux branches.

</details>

<details>
<summary>Correction</summary>

Les trois problèmes du commit de `ai-slop` :

1. **Dépendance inutile** : `pandas` est ajouté à `requirements.txt` pour écrire un CSV, alors que le module `csv` de la bibliothèque standard le fait très bien.
2. **Bug de pagination** : `start = page * size`. Dans le reste de l'API, la première page est la page 1 : ici, la page 1 saute les `size` premières tâches (avec `size=10`, elle commence à la tâche 11). La fonction `paginate` de `app/utils.py` fait déjà le bon calcul.
3. **Bug de filtre** : `SELECT * FROM tasks` sans `WHERE deleted = 0`. L'export contient les tâches supprimées (50 lignes au lieu de 44 avec les données de démo).

Et en bonus : des commentaires qui paraphrasent le code, et un test qui ne vérifie que le code HTTP, donc qui passe même avec un export faux.

Une version corrigée de `app/routers/export.py`, sans dépendance :

```python
"""Export des tâches au format CSV."""

import csv
import io
import sqlite3

from fastapi import APIRouter, Depends, Query
from fastapi.responses import Response

from app.db import get_conn
from app.utils import paginate

router = APIRouter(tags=["export"])

COLUMNS = ["id", "title", "description", "status", "priority", "due_date", "created_at"]


@router.get("/export")
def export_tasks(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    conn: sqlite3.Connection = Depends(get_conn),
):
    """Exporte une page de tâches non supprimées au format CSV."""
    rows = conn.execute("SELECT * FROM tasks WHERE deleted = 0 ORDER BY id").fetchall()
    tasks = paginate([dict(row) for row in rows], page, size)["items"]
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=COLUMNS, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(tasks)
    return Response(
        content=output.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=tasks_page_{page}.csv"},
    )
```

</details>

### Étape 3 · Le bug 4, en 4 phases (15 min, fin visée 16h10)

Symptôme : `GET /stats` ne compte pas le même nombre de tâches que `GET /tasks`.

- [ ] Installer Superpowers dans votre assistant (Claude Code : `/plugin install superpowers@claude-plugins-official` ; autres assistants : voir le [README de Superpowers](https://github.com/obra/superpowers)).
- [ ] Interroger la carte du code avec Graphify. La carte est **déjà générée** : c'est le dossier `graphify-out/` à la racine du projet (`graph.json`, `graph.html`, `GRAPH_REPORT.md`). Pas besoin de la créer, il suffit d'installer l'outil qui la lit :

  ```bash
  uv tool install graphifyy          # deux « y » : c'est le nom du paquet
  graphify explain "get_stats"       # depuis la racine du projet, là où se trouve graphify-out/
  ```

  Pour voir la carte en image, ouvrez `graphify-out/graph.html` dans un navigateur (connexion internet nécessaire).
- [ ] Demander à l'agent un debug en 4 phases : aucune correction avant d'avoir trouvé la cause racine.

**Vérification.** Un test vu rouge, puis vert, et la cause notée dans `AI_LOG.md` : dans quel fichier était-elle, et pourquoi pas là où le symptôme apparaît ?

<details>
<summary>Astuce</summary>

- **`graphify: command not found`** juste après l'installation : lancez `uv tool update-shell`, puis ouvrez un nouveau terminal.
- **Le dossier `graphify-out/` n'est pas là** (kit récupéré autrement que par le zip) : `graphify update .` le reconstruit en local, sans IA ni clé d'API.
- La carte date d'avant la mission 1 : elle parle encore de `calc`, que vous avez renommée `build_report`. C'est normal ; `graphify update .` la met à jour.
- `graphify explain "get_stats"` liste les deux fonctions dont dépend la route. L'une est déjà couverte par des tests verts : la cause est probablement dans l'autre.
- Comparez avec `GET /tasks` : quel filtre la liste applique-t-elle que les statistiques n'appliquent pas ?
- Si l'agent propose un correctif dès sa première réponse, demandez-lui d'abord la phase 1 : reproduire et localiser la cause.

</details>

<details>
<summary>Correction</summary>

**Phase 1, trouver la cause.** `graphify explain "get_stats"` montre que la route dépend de deux fonctions : `calc` (devenue `build_report` en mission 1) et `all_tasks`. `calc` est couverte par des tests verts : elle calcule juste à partir de ce qu'on lui donne. Le problème est donc dans ce qu'on lui donne : `all_tasks` dans `app/db.py` lit **toutes** les tâches, y compris les supprimées, alors que `GET /tasks` filtre `deleted = 0`. Avec les données de démo : 50 tâches dans `/stats`, 44 dans `/tasks`.

Le symptôme apparaît dans une route, mais la cause est dans la couche d'accès aux données : c'est pour ça que corriger la route aurait été une erreur.

**Correction**, dans `app/db.py` :

```python
def all_tasks(conn: sqlite3.Connection) -> list[dict]:
    """Toutes les tâches non supprimées, pour les statistiques et les exports."""
    return [dict(row) for row in conn.execute("SELECT * FROM tasks WHERE deleted = 0 ORDER BY id")]
```

**Test**, par exemple dans un nouveau fichier `tests/test_stats.py` :

```python
def test_stats_ignore_deleted_tasks(client):
    kept = client.post("/tasks", json={"title": "Gardée"}).json()
    removed = client.post("/tasks", json={"title": "Supprimée"}).json()
    client.patch(f"/tasks/{kept['id']}", json={"status": "done"})
    client.delete(f"/tasks/{removed['id']}")
    stats = client.get("/stats").json()
    assert stats["total"] == 1
    assert stats["completion_rate"] == 100.0
```

</details>

### Étape 4 · Une évolution propre (20 min, fin visée 16h30)

Demande : ajouter à `GET /tasks` un filtre `priority` et un tri `sort=due_date`.

- [ ] Installer Ponytail (Claude Code : `/plugin marketplace add DietrichGebert/ponytail`, puis `/plugin install ponytail@ponytail` ; autres assistants : le fichier de règles du [dépôt Ponytail](https://github.com/DietrichGebert/ponytail)).
- [ ] Faire écrire la spec d'abord : l'agent pose ses questions, vous validez.
- [ ] Faire écrire le test avant le code, et le voir échouer.
- [ ] Laisser l'agent coder, puis le relecteur relit le diff dans VS Code avant le commit.

**Vérification.** `pytest -q` est vert, aucune dépendance n'a été ajoutée, et le relecteur sait expliquer chaque ligne du diff.

<details>
<summary>Astuce</summary>

- Questions à trancher dans la spec : filtre et tri s'appliquent-ils avant ou après la pagination ? Où vont les tâches sans date d'échéance dans le tri ? Que renvoie une priorité inconnue ?
- `list_tasks` a déjà un filtre `status` : le nouveau filtre doit lui ressembler. Si l'agent réécrit la pagination au lieu de réutiliser `paginate`, refusez le diff.
- Les tâches supprimées doivent rester exclues : ajoutez ce cas à vos tests.

</details>

<details>
<summary>Correction</summary>

Une spec possible : le filtre et le tri s'appliquent **avant** la pagination, les tâches sans date d'échéance vont **à la fin** du tri, une priorité inconnue renvoie une erreur 422 (FastAPI le fait tout seul grâce à l'énumération `Priority`), et les tâches supprimées restent exclues.

Les changements dans `app/routers/tasks.py` :

```python
from typing import Literal                         # nouvel import, avec les autres

from app.enums import Priority, Status             # Priority ajouté


@router.get("", response_model=TaskPage)
def list_tasks(
    q: str | None = None,
    status: Status | None = None,
    priority: Priority | None = None,              # nouveau
    sort: Literal["id", "due_date"] = "id",        # nouveau
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    conn: sqlite3.Connection = Depends(get_conn),
):
    """Liste les tâches, avec recherche, filtres par statut et priorité, et tri."""
    rows = conn.execute("SELECT * FROM tasks WHERE deleted = 0 ORDER BY id").fetchall()
    tasks = []
    for row in rows:
        if status and row["status"] != status:
            continue
        if priority and row["priority"] != priority:   # nouveau
            continue
        if q and normalize_text(q) not in row["title"].lower():
            continue
        tasks.append(build_task(conn, row))
    if sort == "due_date":                             # nouveau : sans date en dernier
        tasks.sort(key=lambda task: (task["due_date"] is None, task["due_date"] or ""))
    return paginate(tasks, page, size)                 # paginate réutilisée
```

Les tests, dans `tests/test_tasks.py` :

```python
def test_filter_by_priority(client):
    create(client, title="Urgente", priority="high")
    create(client, title="Normale", priority="medium")
    page = client.get("/tasks", params={"priority": "high"}).json()
    assert [task["title"] for task in page["items"]] == ["Urgente"]


def test_sort_by_due_date_puts_tasks_without_date_last(client):
    create(client, title="Sans date")
    create(client, title="Plus tard", due_date="01/06/2026")
    create(client, title="Bientôt", due_date="10/01/2026")
    page = client.get("/tasks", params={"sort": "due_date"}).json()
    assert [task["title"] for task in page["items"]] == ["Bientôt", "Plus tard", "Sans date"]
```

Dans la relecture, le relecteur vérifie surtout trois choses : aucune ligne ajoutée dans `requirements.txt`, `paginate` réutilisée plutôt que réécrite, et le filtre `deleted = 0` toujours présent.

</details>

---

## Bonus · Un projet libre sur votre GitHub

Mission 3 terminée avant 16h30 ? Démarrez un petit projet à vous, dans l'esprit de la journée : si c'est douloureux, automatisez-le. Vous pourrez le poursuivre après le cours.

Quelques idées :

- un script qui automatise une tâche répétitive de vos projets (installation, nettoyage, sauvegarde) ;
- un petit outil en ligne de commande (prise de notes, convertisseur, minuteur Pomodoro) ;
- une mini API FastAPI sur un sujet qui vous plaît.

- [ ] Créer un dépôt vide sur votre GitHub, le cloner et travailler dedans.
- [ ] Partir sur de bonnes bases : un `AGENTS.md` dès le premier commit, un script qui lance les tests en une commande, un `.gitignore` qui exclut `.env`.
- [ ] Coder avec votre assistant et les méthodes du jour : spec d'abord, test vu rouge, Ponytail, diff relu par le relecteur.
- [ ] Tenir un `AI_LOG.md` et un README qui explique comment lancer le projet.
- [ ] Pousser sur GitHub et envoyer le lien au formateur.

<details>
<summary>Astuce</summary>

- Gardez-le petit : une seule fonctionnalité qui marche vaut mieux que trois commencées.
- Réutilisez ce que vous avez construit aujourd'hui : votre script `reset_dev`, vos snippets, votre `AGENTS.md`.
- Créez le dépôt sur GitHub sans README ni `.gitignore` si vous partez d'un dossier existant : vous éviterez un conflit au premier push.

</details>

---

## 16h30 · Bilan (30 min)

- [ ] Compléter `AI_LOG.md`, une réponse par ligne :
  1. Outil(s) utilisé(s)
  2. Ce que nous avons demandé à l'agent
  3. Ce que nous avons rejeté ou simplifié dans son diff, et pourquoi
  4. Le test vérifié : son nom, vu rouge puis vert
  5. Ce que nous saurions expliquer sans l'IA
- [ ] Commiter. Il n'y a rien à rendre : le travail reste sur votre machine.
- [ ] Chacun note son plan personnel sur Slido : 3 raccourcis, 1 snippet ou script, 1 habitude d'organisation à tester cette semaine.

Pendant ses passages, le formateur choisit 2 diffs pour un Code Roast bienveillant : pouvait-on faire plus simple ?
