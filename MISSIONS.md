# Missions de l'après-midi

Cet après-midi, en binôme, vous appliquez sur ce Starter Kit tout ce qui a été montré le matin. Chaque étape se termine par une **vérification** : ne passez à la suivante que lorsqu'elle est réussie.

Sous chaque étape, un menu **Astuce** s'ouvre d'un clic si vous êtes bloqués. Essayez d'abord sans : l'astuce donne une piste, pas la réponse.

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

### Étape 2 · Un script pour la tâche manuelle (20 min, fin visée 14h20)

Le README décrit 6 commandes à taper à la main avant chaque démo (section « Démarrer le projet »).

- [ ] Écrire `scripts/reset_dev.sh` (macOS, Linux, Git Bash) ou `scripts/reset_dev.ps1` (Windows) qui les enchaîne et s'arrête à la première erreur.
- [ ] Le lancer depuis VS Code : une tâche dans `.vscode/tasks.json`, liée à un raccourci clavier.
- [ ] Bonus : un hook pre-commit qui lance `ruff check .` et bloque le commit s'il échoue.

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
- Le hook : un fichier `.git/hooks/pre-commit` (sans extension, rendu exécutable avec `chmod +x`) qui commence par `#!/bin/sh` et lance `ruff check .`. Si la commande échoue, le commit est refusé. Sous Windows, Git l'exécute aussi, via son propre shell.

</details>

### Étape 3 · Snippets et génération (25 min, fin visée 14h45)

- [ ] Créer 2 snippets : un test pytest et une route FastAPI, avec au moins 2 champs à remplir chacun (`.vscode/*.code-snippets`).
- [ ] Générer l'entité `projects` (nom, description, couleur) sur le modèle de `tags` : routeur, schémas, table et tests. Au choix : un script Jinja2 ou un template Copier. Le README le signale dans « Dette connue ».
- [ ] Commiter les snippets et le template, pas seulement le code généré.

**Vérification.** Chaque snippet se déplie avec son préfixe. `pytest -q` passe avec les nouveaux tests de `projects`, et `GET /projects` répond dans http://127.0.0.1:8000/docs.

<details>
<summary>Astuce : les snippets</summary>

- Ctrl+Shift+P → « Snippets: Configure Snippets » → « Nouveau fichier de snippets pour le dossier… » crée le fichier dans `.vscode/`.
- Un snippet a un `prefix` (ce que vous tapez), un `body` (les lignes) et des champs `${1:nom}`, `${2:valeur}` que Tab fait parcourir. `$0` place le curseur final.
- Partez d'un test existant de `tests/test_tags.py` : copiez-le dans `body`, puis remplacez ce qui change par des champs.

</details>

<details>
<summary>Astuce : générer l'entité</summary>

- Commencez par repérer tout ce que `tags` touche : `app/routers/tags.py`, les schémas `Tag…` dans `app/schemas.py`, la table dans `app/db.py`, le routeur branché dans `app/main.py`, `tests/test_tags.py`.
- Un générateur Jinja2 tient en quelques lignes : un template où `tag` devient `{{ name }}` et `tags` devient `{{ plural }}`, et un script qui fait `Template(texte).render(name="project", plural="projects")` puis écrit le fichier.
- Générez d'abord le routeur seul et lancez les tests, puis ajoutez les autres fichiers un par un.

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

### Étape 2 · Relire un diff généré (10 min, fin visée 15h55)

La branche `ai-slop` contient un export CSV écrit par une IA sans règles. Relisez-le **sans IA** :

```bash
git diff main...ai-slop
```

- [ ] Trouver les 2 bugs et la dépendance inutile ; utilisez aussi la vue diff de VS Code.
- [ ] Les noter dans `AI_LOG.md`, puis voter sur Wooclap.

<details>
<summary>Astuce</summary>

- **La dépendance :** quel fichier de dépendances a changé ? La bibliothèque standard de Python sait-elle déjà écrire du CSV ?
- **Bug 1 :** comparez le calcul de pagination de l'export avec la fonction `paginate` de `app/utils.py`. Les pages commencent-elles à 0 ou à 1 dans le reste de l'API ?
- **Bug 2 :** comparez la requête SQL de l'export avec celle de `GET /tasks`. Une tâche supprimée apparaît-elle dans l'export ?
- Vue diff dans VS Code : panneau **Source Control**, ou l'extension GitLens pour comparer deux branches.

</details>

### Étape 3 · Le bug 4, en 4 phases (15 min, fin visée 16h10)

Symptôme : `GET /stats` ne compte pas le même nombre de tâches que `GET /tasks`.

- [ ] Installer Superpowers dans votre assistant (Claude Code : `/plugin install superpowers@claude-plugins-official` ; autres assistants : voir le [README de Superpowers](https://github.com/obra/superpowers)).
- [ ] Installer Graphify (`uv tool install graphifyy`) et interroger la carte déjà prête : `graphify explain "get_stats"`.
- [ ] Demander à l'agent un debug en 4 phases : aucune correction avant d'avoir trouvé la cause racine.

**Vérification.** Un test vu rouge, puis vert, et la cause notée dans `AI_LOG.md` : dans quel fichier était-elle, et pourquoi pas là où le symptôme apparaît ?

<details>
<summary>Astuce</summary>

- `graphify explain "get_stats"` liste les deux fonctions dont dépend la route. L'une est déjà couverte par des tests verts : la cause est probablement dans l'autre.
- Comparez avec `GET /tasks` : quel filtre la liste applique-t-elle que les statistiques n'appliquent pas ?
- Si l'agent propose un correctif dès sa première réponse, demandez-lui d'abord la phase 1 : reproduire et localiser la cause.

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
- [ ] Chacun note son plan personnel sur Wooclap : 3 raccourcis, 1 snippet ou script, 1 habitude d'organisation à tester cette semaine.

Pendant ses passages, le formateur choisit 2 diffs pour un Code Roast bienveillant : pouvait-on faire plus simple ?
