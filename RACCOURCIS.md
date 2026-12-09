# Raccourcis clavier pour développer plus vite

Ce mémo rassemble les raccourcis de VS Code, du terminal et du système les plus utiles au quotidien. Ne cherchez pas à tout apprendre : **choisissez-en 3, utilisez-les pendant une semaine, puis ajoutez-en 3 autres.**

> Ouvrez ce fichier mis en forme dans VS Code avec Ctrl+Shift+V (macOS : Cmd+Shift+V), et gardez-le dans un onglet à côté du code.

## Avant de commencer

- **Colonnes.** La colonne « Windows / Linux » vaut pour les deux, sauf quand la cellule précise une différence. La colonne « macOS » remplace Ctrl par Cmd (⌘) et Alt par Option (⌥) dans la plupart des cas.
- **WSL.** Avec VS Code connecté à WSL, l'éditeur tourne sous Windows : ce sont les raccourcis **Windows** qui s'appliquent, même si le terminal est Linux.
- **Clavier AZERTY.** Les raccourcis qui contiennent `/`, `\`, `` ` ``, `[` ou `]` changent souvent de touche sur un clavier français. Par exemple, « commenter une ligne » devient souvent Ctrl+: et « ouvrir le terminal » Ctrl+ù.
- **Trouver la vraie touche.** Ctrl+K puis Ctrl+S ouvre la liste de tous les raccourcis. Cherchez une commande par son nom (« comment », « terminal »…) : la colonne de droite affiche la touche réelle pour votre clavier. C'est aussi là qu'on crée ou modifie un raccourci.
- **Portables.** Si F2, F5 ou F12 changent la luminosité ou le volume, ajoutez la touche Fn (Fn+F2), ou activez le verrouillage Fn (souvent Fn+Échap).

## Les 15 à connaître en premier

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Palette de commandes : toutes les actions, par leur nom | Ctrl+Shift+P | Cmd+Shift+P |
| Ouvrir un fichier par son nom | Ctrl+P | Cmd+P |
| Aller à une fonction ou classe du fichier | Ctrl+Shift+O | Cmd+Shift+O |
| Aller à la définition | F12 | F12 |
| Revenir à l'endroit précédent | Alt+← (Linux : Ctrl+Alt+-) | Ctrl+- |
| Trouver toutes les références | Shift+F12 | Shift+F12 |
| Renommer partout (refactoring) | F2 | F2 |
| Actions rapides : import manquant, correction | Ctrl+. | Cmd+. |
| Sélectionner l'occurrence suivante (multi-curseur) | Ctrl+D | Cmd+D |
| Déplacer la ligne | Alt+↑ / Alt+↓ | Option+↑ / Option+↓ |
| Dupliquer la ligne | Shift+Alt+↓ (Linux : Ctrl+Shift+Alt+↓) | Shift+Option+↓ |
| Supprimer la ligne | Ctrl+Shift+K | Cmd+Shift+K |
| Commenter / décommenter | Ctrl+/ (AZERTY : souvent Ctrl+:) | Cmd+/ |
| Ouvrir / fermer le terminal | Ctrl+` (AZERTY : souvent Ctrl+ù) | Ctrl+` |
| Rechercher dans tout le projet | Ctrl+Shift+F | Cmd+Shift+F |

---

## Interface et fenêtres

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Palette de commandes | Ctrl+Shift+P ou F1 | Cmd+Shift+P ou F1 |
| Paramètres | Ctrl+, | Cmd+, |
| Liste des raccourcis clavier | Ctrl+K Ctrl+S | Cmd+K Cmd+S |
| Afficher / masquer la barre latérale | Ctrl+B | Cmd+B |
| Explorateur de fichiers | Ctrl+Shift+E | Cmd+Shift+E |
| Recherche dans le projet | Ctrl+Shift+F | Cmd+Shift+F |
| Contrôle de code source (Git) | Ctrl+Shift+G | Ctrl+Shift+G |
| Exécuter et déboguer | Ctrl+Shift+D | Cmd+Shift+D |
| Extensions | Ctrl+Shift+X | Cmd+Shift+X |
| Afficher / masquer le panneau du bas | Ctrl+J | Cmd+J |
| Panneau « Problèmes » (erreurs, avertissements) | Ctrl+Shift+M | Cmd+Shift+M |
| Mode zen (plein écran sans distraction) | Ctrl+K Z | Cmd+K Z |
| Zoom avant / arrière | Ctrl+= / Ctrl+- | Cmd+= / Cmd+- |
| Plein écran | F11 | Ctrl+Cmd+F |
| Nouvelle fenêtre | Ctrl+Shift+N | Cmd+Shift+N |

## Fichiers et onglets

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Ouvrir un fichier par son nom (tapez quelques lettres) | Ctrl+P | Cmd+P |
| Basculer entre les derniers fichiers ouverts | Ctrl+Tab | Ctrl+Tab |
| Onglet suivant / précédent | Ctrl+PgDn / Ctrl+PgUp | Cmd+Option+→ / Cmd+Option+← |
| Fermer l'onglet | Ctrl+W | Cmd+W |
| Rouvrir l'onglet fermé | Ctrl+Shift+T | Cmd+Shift+T |
| Fermer tous les onglets | Ctrl+K Ctrl+W | Cmd+K Cmd+W |
| Enregistrer / tout enregistrer | Ctrl+S / Ctrl+K S | Cmd+S / Cmd+Option+S |
| Diviser l'éditeur en deux | Ctrl+\ | Cmd+\ |
| Aller au 1er, 2e, 3e groupe d'éditeurs | Ctrl+1 / Ctrl+2 / Ctrl+3 | Cmd+1 / Cmd+2 / Cmd+3 |
| Aperçu Markdown / aperçu à côté | Ctrl+Shift+V / Ctrl+K V | Cmd+Shift+V / Cmd+K V |
| Garder un onglet « aperçu » ouvert (titre en italique) | Ctrl+K Enter | Cmd+K Enter |
| Renommer le fichier sélectionné dans l'explorateur | F2 | Entrée |

## Édition de lignes

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Couper / copier la ligne entière (sans rien sélectionner) | Ctrl+X / Ctrl+C | Cmd+X / Cmd+C |
| Supprimer la ligne | Ctrl+Shift+K | Cmd+Shift+K |
| Déplacer la ligne vers le haut / le bas | Alt+↑ / Alt+↓ | Option+↑ / Option+↓ |
| Dupliquer la ligne vers le haut / le bas | Shift+Alt+↑ / ↓ (Linux : Ctrl+Shift+Alt+↑ / ↓) | Shift+Option+↑ / ↓ |
| Insérer une ligne en dessous / au-dessus | Ctrl+Entrée / Ctrl+Shift+Entrée | Cmd+Entrée / Cmd+Shift+Entrée |
| Indenter / désindenter | Ctrl+] / Ctrl+[ (ou Tab / Shift+Tab) | Cmd+] / Cmd+[ |
| Commenter / décommenter les lignes | Ctrl+/ (AZERTY : souvent Ctrl+:) | Cmd+/ |
| Commentaire de bloc (en Python : entoure de `"""`) | Shift+Alt+A | Shift+Option+A |
| Annuler / rétablir | Ctrl+Z / Ctrl+Y (Linux : Ctrl+Shift+Z) | Cmd+Z / Cmd+Shift+Z |
| Retour à la ligne automatique (lignes longues) | Alt+Z | Option+Z |
| Supprimer les espaces en fin de ligne | Ctrl+K Ctrl+X | Cmd+K Cmd+X |

## Multi-curseur et sélection

Le multi-curseur permet de modifier plusieurs endroits en même temps : on tape une fois, tous les curseurs écrivent.

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Ajouter un curseur à la souris | Alt+clic | Option+clic |
| Ajouter un curseur au-dessus / en dessous | Ctrl+Alt+↑ / ↓ (Linux : Shift+Alt+↑ / ↓) | Cmd+Option+↑ / ↓ |
| Sélectionner le mot, puis ajouter l'occurrence suivante | Ctrl+D | Cmd+D |
| Passer une occurrence (la retirer et aller à la suivante) | Ctrl+K Ctrl+D | Cmd+K Cmd+D |
| Annuler le dernier curseur ajouté | Ctrl+U | Cmd+U |
| Sélectionner toutes les occurrences de la sélection | Ctrl+Shift+L | Cmd+Shift+L |
| Modifier toutes les occurrences du mot (texte, pas refactoring) | Ctrl+F2 | Cmd+F2 |
| Un curseur à la fin de chaque ligne sélectionnée | Shift+Alt+I | Shift+Option+I |
| Sélectionner la ligne entière | Ctrl+L | Cmd+L |
| Agrandir / réduire la sélection (mot, expression, bloc…) | Shift+Alt+→ / ← | Ctrl+Shift+Cmd+→ / ← |
| Sélection en colonne (rectangle) | Shift+Alt+glisser | Shift+Option+glisser |
| Revenir à un seul curseur | Échap | Échap |

> **Ctrl+D ou Ctrl+F2 ?** Ctrl+D ajoute les occurrences une par une : vous voyez chacune et pouvez vous arrêter. Ctrl+F2 les prend toutes d'un coup, y compris dans les commentaires et les chaînes. Pour renommer une variable, ni l'un ni l'autre : **F2**.

## Navigation dans le code

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Aller à une ligne | Ctrl+G | Ctrl+G |
| Aller à une fonction ou classe du fichier | Ctrl+Shift+O (tapez `:` pour grouper par type) | Cmd+Shift+O |
| Aller à un symbole dans tout le projet | Ctrl+T | Cmd+T |
| Aller à la définition | F12 | F12 |
| Voir la définition sans quitter le fichier (aperçu) | Alt+F12 | Option+F12 |
| Ouvrir la définition à côté | Ctrl+K F12 | Cmd+K F12 |
| Voir les références (aperçu) | Shift+F12 | Shift+F12 |
| Lister toutes les références dans un panneau | Shift+Alt+F12 | Shift+Option+F12 |
| Revenir en arrière / repartir en avant | Alt+← / Alt+→ (Linux : Ctrl+Alt+- / Ctrl+Shift+-) | Ctrl+- / Ctrl+Shift+- |
| Aller à la parenthèse ou accolade correspondante | Ctrl+Shift+\ | Cmd+Shift+\ |
| Début / fin de ligne | Début / Fin | Cmd+← / Cmd+→ |
| Début / fin du fichier | Ctrl+Début / Ctrl+Fin | Cmd+↑ / Cmd+↓ |
| Mot précédent / suivant | Ctrl+← / Ctrl+→ | Option+← / Option+→ |
| Erreur suivante / précédente | F8 / Shift+F8 | F8 / Shift+F8 |
| Plier / déplier le bloc | Ctrl+Shift+[ / Ctrl+Shift+] | Cmd+Option+[ / Cmd+Option+] |
| Tout plier / tout déplier | Ctrl+K Ctrl+0 / Ctrl+K Ctrl+J | Cmd+K Cmd+0 / Cmd+K Cmd+J |

## Aide au code et refactoring

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Ouvrir les suggestions (complétion, snippets) | Ctrl+Espace | Ctrl+Espace |
| Afficher les paramètres de la fonction | Ctrl+Shift+Espace | Cmd+Shift+Espace |
| Afficher la documentation au survol, au clavier | Ctrl+K Ctrl+I | Cmd+K Cmd+I |
| Actions rapides : import manquant, correction proposée | Ctrl+. | Cmd+. |
| Renommer un symbole partout, y compris les imports | F2 | F2 |
| Menu « Refactoriser » : extraire une méthode, une variable… | Ctrl+Shift+R | Ctrl+Shift+R |
| Formater le fichier | Shift+Alt+F (Linux : Ctrl+Shift+I) | Shift+Option+F |
| Formater la sélection | Ctrl+K Ctrl+F | Cmd+K Cmd+F |
| Insérer un snippet par son nom | Ctrl+Shift+P → « Snippets: Insert Snippet » | Cmd+Shift+P → idem |

> **Snippets.** Dans ce projet, le réglage `"editor.tabCompletion": "on"` permet de taper le préfixe d'un snippet (par exemple `ttest`) puis Tab pour l'insérer.

## Rechercher et remplacer

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Rechercher dans le fichier | Ctrl+F | Cmd+F |
| Remplacer dans le fichier | Ctrl+H | Cmd+Option+F |
| Résultat suivant / précédent | Entrée ou F3 / Shift+Entrée ou Shift+F3 | Cmd+G / Cmd+Shift+G |
| Sélectionner tous les résultats (multi-curseur) | Alt+Entrée | Option+Entrée |
| Activer : respecter la casse / mot entier / expression régulière | Alt+C / Alt+W / Alt+R | Cmd+Option+C / W / R |
| Remplacer tout (dans la barre de remplacement) | Ctrl+Alt+Entrée | Cmd+Entrée |
| Rechercher / remplacer dans tout le projet | Ctrl+Shift+F / Ctrl+Shift+H | Cmd+Shift+F / Cmd+Shift+H |

> **Expressions régulières.** Avec Alt+R activé, `(\S+) = \1 \+ 1` remplacé par `$1 += 1` transforme tous les `x = x + 1` en `x += 1` d'un coup. `$1` reprend ce qui est entre les premières parenthèses.

## Débogage

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Démarrer / continuer | F5 | F5 |
| Exécuter sans débogage | Ctrl+F5 | Ctrl+F5 |
| Arrêter / redémarrer | Shift+F5 / Ctrl+Shift+F5 | Shift+F5 / Cmd+Shift+F5 |
| Poser / retirer un point d'arrêt | F9 | F9 |
| Pas à pas principal (exécuter la ligne) | F10 | F10 |
| Pas à pas détaillé (entrer dans la fonction) | F11 | F11 |
| Pas à pas sortant (finir la fonction) | Shift+F11 | Shift+F11 |
| Point d'arrêt conditionnel, logpoint | Clic droit dans la marge | Clic droit dans la marge |
| Exécuter jusqu'au curseur | Clic droit → « Run to Cursor » | idem |

## Terminal intégré et tâches

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Ouvrir / fermer le terminal | Ctrl+` (AZERTY : souvent Ctrl+ù) | Ctrl+` |
| Nouveau terminal | Ctrl+Shift+` | Ctrl+Shift+` |
| Copier / coller dans le terminal | Ctrl+C / Ctrl+V (Linux : Ctrl+Shift+C / Ctrl+Shift+V) | Cmd+C / Cmd+V |
| Lancer la tâche de build | Ctrl+Shift+B | Cmd+Shift+B |
| Lancer une tâche (`.vscode/tasks.json`) | Ctrl+Shift+P → « Tasks: Run Task » | Cmd+Shift+P → idem |

## Dans le terminal (bash, zsh, WSL, Git Bash)

Ces raccourcis viennent du shell : ils marchent dans tous les terminaux, pas seulement dans VS Code. Sur macOS aussi, c'est bien Ctrl et non Cmd.

| Action | Raccourci |
| --- | --- |
| Rechercher dans l'historique des commandes (rappuyer pour remonter) | Ctrl+R |
| Commande précédente / suivante | ↑ / ↓ |
| Compléter un nom de fichier ou de commande | Tab (deux fois : toutes les possibilités) |
| Début / fin de la ligne | Ctrl+A / Ctrl+E |
| Mot précédent / suivant | Alt+B / Alt+F |
| Effacer jusqu'au début / jusqu'à la fin de la ligne | Ctrl+U / Ctrl+K |
| Effacer le mot précédent | Ctrl+W |
| Effacer l'écran | Ctrl+L |
| Interrompre la commande en cours (serveur, tests…) | Ctrl+C |
| Quitter le shell ou le programme interactif (`python`…) | Ctrl+D |
| Réutiliser le dernier argument de la commande précédente | Alt+. |
| Relancer la commande précédente | `!!` puis Entrée |
| Revenir au dossier précédent | `cd -` |

Dans PowerShell : Ctrl+R et Tab fonctionnent aussi, F7 affiche l'historique (dans l'ancienne console Windows) et `cls` efface l'écran.

## Système : fenêtres, bureaux, presse-papiers

| Action | Windows | macOS |
| --- | --- | --- |
| Passer d'une application à l'autre | Alt+Tab | Cmd+Tab |
| Ancrer la fenêtre à gauche / à droite de l'écran | Win+← / Win+→ | Glisser vers le bord (ou Rectangle, gratuit) |
| Nouveau bureau virtuel | Win+Ctrl+D | Ctrl+↑ puis « + » |
| Bureau virtuel précédent / suivant | Win+Ctrl+← / → | Ctrl+← / Ctrl+→ |
| Historique du presse-papiers | Win+V (à activer une fois) | (Raycast ou Maccy, gratuits) |
| Capture d'une zone de l'écran | Win+Shift+S | Cmd+Shift+4 |
| Verrouiller la session | Win+L | Ctrl+Cmd+Q |

> **Un bureau par contexte.** Un bureau pour le code (VS Code, terminal), un pour la documentation, un pour la messagerie : on change de contexte en un raccourci, et les notifications restent hors de vue pendant qu'on code.

## Raccourcis des extensions du cours

Les extensions s'utilisent surtout via la palette (Ctrl+Shift+P) : tapez leur nom pour voir leurs commandes.

| Extension | Commande utile |
| --- | --- |
| Python (Pylance) | « Python: Select Interpreter » pour choisir le `.venv` |
| GitLens | « GitLens: Toggle File Blame » pour voir l'auteur de chaque ligne |
| CodeSnap | Sélectionner du code, puis « CodeSnap » pour une capture propre |
| Markdown All in One | Ctrl+B / Ctrl+I : gras / italique dans un fichier Markdown ; « Create Table of Contents » |
| Pomodoro Timer | « Pomodoro » dans la palette pour démarrer ou mettre en pause |
| Path Intellisense | Automatique : tapez `"./"` dans une chaîne pour compléter un chemin |

## Créer ses propres raccourcis

1. Ctrl+K Ctrl+S ouvre la liste des raccourcis.
2. Cherchez la commande, double-cliquez dessus, appuyez sur la combinaison voulue, puis Entrée.
3. Pour un raccourci qui lance une tâche du projet, ouvrez la version JSON (Ctrl+Shift+P → « Preferences: Open Keyboard Shortcuts (JSON) ») et ajoutez par exemple :

   ```jsonc
   { "key": "ctrl+alt+r", "command": "workbench.action.tasks.runTask", "args": "reset dev" }
   ```

   où `"reset dev"` est le `label` exact de la tâche dans `.vscode/tasks.json`.

Avant de choisir une combinaison, cherchez-la dans la liste : si elle est déjà prise, VS Code l'indique.

## Méthode pour les retenir

- **Trois à la fois.** Notez-en 3 sur un post-it collé à l'écran, utilisez-les toute la semaine, puis changez.
- **La souris comme signal.** Chaque fois que vous allez chercher une action dans un menu, regardez le raccourci affiché à côté : c'est votre prochain à apprendre.
- **La palette en secours.** Vous ne connaissez pas le raccourci ? Ctrl+Shift+P et le nom de l'action. La palette affiche aussi le raccourci : la prochaine fois, vous l'aurez.
- **La règle du jour.** Une action faite 3 fois mérite un raccourci, un snippet ou un script.
