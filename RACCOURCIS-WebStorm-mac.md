# Raccourcis clavier WebStorm (macOS) pour développer plus vite

Ce mémo rassemble les raccourcis de WebStorm, du terminal et de macOS les plus utiles au quotidien. Ne cherchez pas à tout apprendre : **choisissez-en 3, utilisez-les pendant une semaine, puis ajoutez-en 3 autres.**

> Gardez ce fichier dans un onglet à côté du code. Pour l'afficher mis en forme, utilisez les boutons d'aperçu en haut à droite de l'éditeur.

**Symboles :** ⌘ Cmd · ⌥ Option · ⌃ Control · ⇧ Shift · ⏎ Entrée · ⌫ Retour arrière

## Avant de commencer

- **Keymap.** Ces raccourcis sont ceux du keymap **macOS** par défaut. Vérifiez-le dans Réglages (⌘,) → Keymap.
- **Clavier AZERTY.** Les raccourcis avec `/`, `[`, `]` ou `-` peuvent changer de touche. Vérifiez la touche réelle dans Réglages → Keymap.
- **Trouver une action.** ⌘⇧A (Find Action) cherche n'importe quelle action par son nom et affiche son raccourci.
- **Touches F.** Sur un MacBook, ajoutez souvent Fn (Fn+⌥+F12), ou activez l'usage des touches F standard dans les réglages clavier de macOS.
- **Conflits avec macOS.** Certains raccourcis (F11, ⌃+flèches) peuvent être pris par le système (Mission Control).

## Les 15 à connaître en premier

| Action | macOS |
| --- | --- |
| Chercher partout (fichiers, classes, actions) | ⇧ ⇧ (deux fois Shift) |
| Trouver une action par son nom | ⌘⇧A |
| Ouvrir un fichier par son nom | ⌘⇧O |
| Fichiers récents | ⌘E |
| Aller à une fonction ou classe du fichier | ⌘F12 |
| Aller à la déclaration | ⌘B ou ⌘+clic |
| Revenir à l'endroit précédent | ⌘[ |
| Trouver toutes les utilisations | ⌥F7 |
| Renommer partout (refactoring) | ⇧F6 |
| Actions rapides : import manquant, correction | ⌥⏎ |
| Sélectionner l'occurrence suivante (multi-curseur) | ⌃G |
| Dupliquer la ligne | ⌘D |
| Supprimer la ligne | ⌘⌫ |
| Commenter / décommenter | ⌘/ |
| Ouvrir / fermer le terminal | ⌥F12 |

---

## Interface et fenêtres

| Action | macOS |
| --- | --- |
| Réglages | ⌘, |
| Structure du projet (fichiers) | ⌘1 |
| Favoris (bookmarks) | ⌘2 |
| Résultats de recherche | ⌘3 |
| Fenêtre Run | ⌘4 |
| Fenêtre Debug | ⌘5 |
| Problèmes (erreurs, avertissements) | ⌘6 |
| Structure du fichier | ⌘7 |
| Git (historique, branches) | ⌘9 |
| Commit | ⌘0 |
| Fermer le panneau actif | ⇧Échap |
| Masquer tous les panneaux | ⌘⇧F12 |
| Revenir au dernier panneau | F12 |
| Plein écran | ⌃⌘F |
| Mode zen | ⌘⇧A → « Zen Mode » |

## Fichiers et onglets

| Action | macOS |
| --- | --- |
| Ouvrir un fichier par son nom | ⌘⇧O |
| Fichiers récents | ⌘E |
| Emplacements récemment modifiés ou visités | ⌘⇧E |
| Basculer entre fichiers et panneaux | ⌃Tab |
| Onglet précédent / suivant | ⌘⇧[ / ⌘⇧] |
| Fermer l'onglet | ⌘W |
| Nouveau fichier (dans l'explorateur) | ⌘N |
| Enregistrer (automatique par défaut) | ⌘S |
| Renommer le fichier sélectionné | ⇧F6 |
| Diviser l'éditeur | ⌘⇧A → « Split Right » |

## Édition de lignes

| Action | macOS |
| --- | --- |
| Couper / copier la ligne (sans sélection) | ⌘X / ⌘C |
| Coller depuis l'historique | ⌘⇧V |
| Dupliquer la ligne ou la sélection | ⌘D |
| Supprimer la ligne | ⌘⌫ |
| Déplacer la ligne | ⌥⇧↑ / ↓ |
| Déplacer l'instruction entière (bloc, fonction) | ⌘⇧↑ / ↓ |
| Nouvelle ligne en dessous / au-dessus | ⇧⏎ / ⌘⌥⏎ |
| Fusionner les lignes | ⌃⇧J |
| Indenter / désindenter | Tab / ⇧Tab |
| Commentaire de ligne / de bloc | ⌘/ / ⌘⌥/ |
| Majuscules / minuscules | ⌘⇧U |
| Annuler / rétablir | ⌘Z / ⌘⇧Z |

## Multi-curseur et sélection

| Action | macOS |
| --- | --- |
| Ajouter un curseur à la souris | ⌥⇧+clic |
| Ajouter un curseur au-dessus / en dessous | ⌥ deux fois (maintenir) puis ↑ / ↓ |
| Sélectionner le mot, puis l'occurrence suivante | ⌃G |
| Retirer la dernière occurrence | ⌃⇧G |
| Sélectionner toutes les occurrences | ⌃⌘G |
| Curseur à la fin de chaque ligne sélectionnée | ⌥⇧G |
| Agrandir / réduire la sélection | ⌥↑ / ⌥↓ |
| Sélection en colonne | ⌥+glisser ou ⌘⇧8 (mode colonne) |
| Revenir à un seul curseur | Échap |

> Pour renommer une variable, n'utilisez pas le multi-curseur : **⇧F6**.

## Navigation dans le code

| Action | macOS |
| --- | --- |
| Aller à une ligne | ⌘L |
| Aller à une classe | ⌘O |
| Aller à un symbole du projet | ⌘⌥O |
| Fonctions et classes du fichier | ⌘F12 |
| Aller à la déclaration | ⌘B |
| Aller à l'implémentation | ⌘⌥B |
| Aperçu de la définition | ⌘Y |
| Afficher les utilisations (fenêtre flottante) | ⌘⌥F7 |
| Revenir en arrière / repartir en avant | ⌘[ / ⌘] |
| Dernier endroit modifié | ⌘⇧⌫ |
| Accolade correspondante | ⌃M |
| Début / fin de ligne | ⌘← / ⌘→ |
| Mot précédent / suivant | ⌥← / ⌥→ |
| Erreur suivante / précédente | F2 / ⇧F2 |
| Plier / déplier le bloc | ⌘- / ⌘+ |
| Tout plier / tout déplier | ⌘⇧- / ⌘⇧+ |

## Aide au code et refactoring

| Action | macOS |
| --- | --- |
| Complétion | ⌃Espace |
| Paramètres de la fonction | ⌘P |
| Documentation | F1 |
| Actions rapides | ⌥⏎ |
| Générer du code | ⌘N |
| Entourer avec (if, try…) | ⌘⌥T |
| Menu Refactoriser | ⌃T |
| Renommer | ⇧F6 |
| Extraire une variable / une constante / une méthode | ⌘⌥V / ⌘⌥C / ⌘⌥M |
| Intégrer (inline) | ⌘⌥N |
| Déplacer | F6 |
| Reformater le code | ⌘⌥L |
| Nettoyer les imports | ⌃⌥O |
| Insérer un Live Template | ⌘J |

> **Live Templates.** Tapez l'abréviation puis Tab. Créez les vôtres dans Réglages → Editor → Live Templates.

## Rechercher et remplacer

| Action | macOS |
| --- | --- |
| Rechercher / remplacer dans le fichier | ⌘F / ⌘R |
| Résultat suivant / précédent | ⌘G / ⌘⇧G |
| Rechercher / remplacer dans le projet | ⌘⇧F / ⌘⇧R |
| Casse, mot entier, expression régulière | Icônes dans la barre de recherche |

> **Expressions régulières.** Avec l'option activée, `(\S+) = \1 \+ 1` remplacé par `$1 += 1` transforme `x = x + 1` en `x += 1`.

## Exécution et débogage

| Action | macOS |
| --- | --- |
| Exécuter / déboguer la configuration courante | ⌃R / ⌃D |
| Choisir puis exécuter / déboguer | ⌃⌥R / ⌃⌥D |
| Arrêter | ⌘F2 |
| Poser / retirer un point d'arrêt | ⌘F8 |
| Liste des points d'arrêt | ⌘⇧F8 |
| Pas à pas principal | F8 |
| Entrer dans la fonction | F7 |
| Sortir de la fonction | ⇧F8 |
| Continuer | ⌘⌥R |
| Exécuter jusqu'au curseur | ⌥F9 |
| Évaluer une expression | ⌥F8 |

## Git

| Action | macOS |
| --- | --- |
| Commit | ⌘K |
| Push | ⌘⇧K |
| Mettre à jour le projet (pull) | ⌘T |
| Menu des opérations Git | ⌃V |
| Voir l'auteur de chaque ligne | Clic droit dans la marge → « Annotate with Git Blame » |

## Dans le terminal (zsh, bash)

Ces raccourcis viennent du shell. C'est bien Control et non Cmd.

| Action | Raccourci |
| --- | --- |
| Rechercher dans l'historique | ⌃R |
| Commande précédente / suivante | ↑ / ↓ |
| Compléter un nom | Tab |
| Début / fin de ligne | ⌃A / ⌃E |
| Effacer le mot précédent | ⌃W |
| Effacer l'écran | ⌃L |
| Interrompre la commande (serveur, tests…) | ⌃C |
| Quitter le shell | ⌃D |
| Relancer la commande précédente | `!!` puis ⏎ |
| Revenir au dossier précédent | `cd -` |

## macOS : fenêtres, bureaux, presse-papiers

| Action | macOS |
| --- | --- |
| Changer d'application | ⌘Tab |
| Ancrer une fenêtre | Glisser vers le bord (ou Rectangle) |
| Nouveau bureau | ⌃↑ puis « + » |
| Bureau précédent / suivant | ⌃← / ⌃→ |
| Capture d'une zone | ⌘⇧4 |
| Verrouiller la session | ⌃⌘Q |

## Créer ses propres raccourcis

1. Ouvrez Réglages (⌘,) → Keymap.
2. Cherchez l'action, puis clic droit → « Add Keyboard Shortcut ».
3. Appuyez sur la combinaison : WebStorm signale si elle est déjà prise.

## Méthode pour les retenir

- **Trois à la fois.** Notez-en 3 sur un post-it, utilisez-les toute la semaine, puis changez.
- **Key Promoter X.** Ce plugin gratuit affiche le raccourci chaque fois que vous cliquez à la souris.
- **Find Action en secours.** ⌘⇧A et le nom de l'action.
- **La règle du jour.** Une action faite 3 fois mérite un raccourci, un Live Template ou un script.
