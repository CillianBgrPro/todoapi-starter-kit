# Projet · Flashcards : transformer un cours en cartes pour apprendre

Missions terminées ? Place au projet, en binôme, dans un **nouveau dépôt GitHub**. Il se poursuit après le cours.

## Le but

Une flashcard, c'est une question au recto et la réponse au verso. On s'interroge, on retourne la carte, on dit honnêtement si on savait. C'est une des méthodes les plus efficaces pour **mémoriser ses connaissances** : les raccourcis vus en amphi, mais aussi un cours de cyber, de data, d'IA, de réseau…

Le problème : écrire les cartes à la main prend plus de temps que de réviser.

**Objectif du projet : une application web qui prend n'importe quel fichier de cours et le transforme en flashcards pour apprendre.**

```text
fichier de cours  →  cartes proposées  →  relues et validées  →  révision
 (.md, .txt, .pdf)     (règles ou IA)        par vous              (Leitner)
```

Premier fichier de test tout trouvé : `RACCOURCIS.md`, dans le kit. Ses tableaux « Action | Windows / Linux | macOS » donnent directement une question (« Ouvrir un fichier par son nom ? ») et sa réponse (« Ctrl+P »).

## Les règles : les méthodes du jour, pas du « vibe coding »

Demander « fais-moi une app de flashcards » à un agent et tout accepter, c'est exactement ce qu'on a critiqué en amphi. Le projet est noté sur la méthode autant que sur le résultat.

- [ ] **`AGENTS.md` avant la première ligne de code** : la stack, les commandes, les conventions, les interdits.
- [ ] **Un plan validé par le binôme** avant que l'agent ne code (Superpowers : brainstorming puis plan).
- [ ] **Les règles métier testées** : l'import d'un fichier et l'algorithme de révision, chaque test vu rouge puis vert.
- [ ] **Chaque diff relu** avant d'être accepté, et des petits commits.
- [ ] **`AI_LOG.md` tenu à jour**, comme pendant les missions.
- [ ] **Aucun secret dans le dépôt** : clé d'API dans `.env`, `.env` dans `.gitignore` dès le premier commit.
- [ ] **Règle de démo** : chaque membre du binôme sait expliquer n'importe quel fichier du projet.

## Stack conseillée

- **Back** : FastAPI + SQLite, comme le Starter Kit. Vous connaissez maintenant sa structure : routeurs, schémas, tests avec `TestClient`.
- **Front** : HTML, CSS et JavaScript sans framework, servis par FastAPI. Un framework que vous maîtrisez déjà est possible, mais pas un framework à découvrir aujourd'hui.

Autre stack ? Possible, à condition de l'écrire dans `AGENTS.md` et de savoir l'expliquer.

## Le MVP : ce qui doit marcher en premier

Gardez-le petit : une fonctionnalité qui marche vaut mieux que trois commencées.

### Étape 1 · Importer un fichier Markdown, sans IA

L'utilisateur envoie un fichier `.md` ou `.txt`. L'application en tire des cartes avec deux règles simples :

| Dans le fichier | Carte obtenue |
| --- | --- |
| Une ligne de tableau `\| Ouvrir un fichier par son nom \| Ctrl+P \| Cmd+P \|` | Question : la 1re colonne. Réponse : les autres colonnes |
| Une ligne `Question :: Réponse` | Question à gauche de `::`, réponse à droite |

Les cartes d'un même fichier forment un **paquet** (« deck »), au nom du fichier.

**Vérification.** Importer `RACCOURCIS.md` crée un paquet d'environ 140 cartes, sans la ligne d'en-tête ni la ligne `| --- |` de chaque tableau.

### Étape 2 · Réviser avec la méthode de Leitner

Chaque carte est rangée dans une **boîte**, de 1 à 5. Plus la boîte est haute, plus la carte revient tard.

| Boîte | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Revient dans | 1 jour | 2 jours | 4 jours | 8 jours | 16 jours |

- « Je savais » : la carte monte d'une boîte (sans dépasser 5).
- « Je ne savais pas » : la carte retourne en boîte 1.

L'écran de révision affiche les cartes **dues** du paquet une par une : la question, un bouton pour retourner la carte, puis les deux boutons de réponse.

**Vérification.** Des tests couvrent la montée, la descente, la boîte 5 qui reste en 5, et le calcul de la prochaine date de révision.

### Étape 3 · Relire avant d'apprendre

Une carte fausse s'apprend aussi bien qu'une carte juste. Après l'import, les cartes sont en **brouillon** : l'utilisateur peut les corriger, les supprimer ou les valider. Seules les cartes validées entrent en révision.

**Vérification.** Une carte supprimée ou en brouillon n'apparaît jamais à l'écran de révision.

## Ensuite, au choix

- **Générer les cartes avec une IA**, pour les cours qui ne sont pas en tableau. L'application envoie le texte du cours à un modèle (API d'Anthropic, d'OpenAI, de Mistral… ou un modèle local avec Ollama) et reçoit une liste de questions-réponses en JSON. Les cartes générées passent **obligatoirement** par l'étape 3 : l'IA peut se tromper, c'est vous qui validez.
- **Importer un PDF** (par exemple avec la bibliothèque `pypdf`), ou un `.docx`.
- **Plusieurs paquets thématiques** : raccourcis, cyber, data/IA, réseau…
- **Statistiques** : cartes dues aujourd'hui, répartition par boîte, taux de réussite.
- **Export** vers Anki (un CSV avec une colonne recto et une colonne verso).

<details>
<summary>Astuce : démarrer</summary>

- Créez le dépôt sur GitHub, clonez-le, puis écrivez `AGENTS.md`, `.gitignore` (avec `.env`) et un premier test qui échoue. Commitez avant de demander quoi que ce soit à l'agent.
- Reprenez les fichiers du Starter Kit comme modèles : `app/db.py` pour SQLite, un routeur pour les routes, `tests/conftest.py` pour les tests. Votre script `reset_dev` et vos snippets servent aussi.
- Deux tables suffisent : `decks` (id, nom, date d'import) et `cards` (id, deck_id, question, réponse, statut brouillon ou validée, boîte, prochaine révision).

</details>

<details>
<summary>Astuce : tester Leitner sans attendre 16 jours</summary>

- Écrivez la règle comme une **fonction pure**, qui ne lit ni la base ni l'horloge : `next_review(box: int, known: bool, today: date) -> tuple[int, date]`. Elle reçoit la date du jour en paramètre, au lieu d'appeler `date.today()` elle-même.
- Les tests deviennent alors immédiats : `next_review(5, True, date(2026, 12, 16))` doit renvoyer `(5, date(2027, 1, 1))`.
- Pour la démo, un paquet de quelques cartes et un bouton « tout réviser maintenant » évitent d'attendre.

</details>

<details>
<summary>Astuce : générer les cartes avec une IA</summary>

- Demandez une réponse en **JSON strict** et décrivez le format dans le prompt : `[{"question": "...", "answer": "..."}]`. Vérifiez ensuite en Python que le JSON est valide avant de l'enregistrer.
- Testez votre code **sans appeler l'IA** : isolez l'appel dans une fonction, et remplacez-la dans les tests par une fausse fonction qui renvoie un JSON écrit à la main.
- La clé d'API se lit depuis `.env`, jamais depuis le code. Un `.env.example` sans vraie valeur indique quelles variables définir.
- Un long cours dépasse vite la taille de texte qu'accepte un modèle : découpez-le par titre (`##`) et générez section par section.

</details>

## Livrable et démo

- [ ] Le dépôt GitHub, avec un README : à quoi sert l'application, comment la lancer en une commande, une capture d'écran.
- [ ] Le lien envoyé au formateur.
- [ ] Une démo de 3 minutes au bilan, si le temps le permet : importer un fichier, valider quelques cartes, réviser.

| Critère | Ce qu'on regarde |
| --- | --- |
| Ça marche | Un fichier importé devient un paquet révisable |
| Méthode | `AGENTS.md` dès le début, plan, petits commits, diffs relus |
| Tests | Import et Leitner testés, vus rouges puis verts |
| IA maîtrisée | `AI_LOG.md` honnête, aucun secret dans le dépôt, cartes générées relues |
| Compréhension | Chaque membre du binôme explique n'importe quel fichier |
