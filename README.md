# bled

Un petit éditeur de texte et de code pour le terminal, écrit en [Blood](https://github.com/anomalyco/blood) 0.0.26. But : s'ouvrir instantanément.

```sh
blood build -o ./bled   # compile
./bled fichier.rs       # ouvre
./bled-window fichier.rs   # ouvre dans sa propre fenêtre, sans barre de titre (Kitty)
blood test              # tests
bench/startup.py fichier.rs MOT 30 ./bled vi nano   # temps d'ouverture
```

`MOT` est un mot visible sur le premier écran du fichier.

| Touche | Action |
|---|---|
| Ctrl+S, Ctrl+Q ou Ctrl+W | enregistrer, quitter |
| Ctrl+Z, Ctrl+Y ou Ctrl+Maj+Z | annuler, rétablir |
| Ctrl+C, Ctrl+X, Ctrl+V | copier, couper, coller avec le presse-papiers du système (la ligne entière sans sélection) |
| Ctrl+←/→, Ctrl+Retour arrière/Suppr | sauter, effacer un mot |
| Maj + déplacement | sélectionner (Ctrl+Maj+←/→ par mot) |
| Ctrl+A, Ctrl+L, Ctrl+D | sélectionner tout, la ligne, le mot puis l'occurrence suivante |
| Alt+↑/↓, Alt+Maj+↑/↓ | déplacer, dupliquer les lignes |
| Ctrl+Maj+K, Ctrl+/ ou Ctrl+: | supprimer, commenter les lignes |
| Tab, Maj+Tab | décaler les lignes sélectionnées |
| Ctrl+F, Entrée ou F3 | chercher, suivant |
| Ctrl+G | aller à une ligne |
| Souris tout en haut, ou F10 | la barre de menus |
| F1 | tous les raccourcis |
| Ctrl+N, Ctrl+O, Ctrl+R | nouveau texte, ouvrir un fichier, fichiers récents |
| Ctrl+Tab | revenir au fichier précédent |
| Ctrl+Maj+S | enregistrer sous un autre nom |
| Ctrl+Espace | Markdown : menu d'insertion (tableau, case, code, citation, titres, lien…) |
| Ctrl+B, Ctrl+I, Ctrl+T | Markdown : gras, italique, cocher (ou clic sur la case) |
| Entrée, Tab dans une liste | continuer la liste (la finir sur un élément vide), en faire un sous-élément |
| Tab, Maj+Tab dans un tableau | cellule suivante, précédente, en réalignant les colonnes ; une ligne de plus après la dernière |
| Ctrl+V d'une image, ou fichier image déposé | Markdown : insère l'image ; une image copiée est rangée à côté du texte |
| Alt+←, Alt+→ sur une image | Markdown : la réduire, l'agrandir ; la largeur s'écrit dans le texte, `![nom\|400](photo.png)` |
| Clic sous une image en ligne | la charger (par `curl`) ; rien n'est téléchargé sans clic |
| Clic sur le langage en haut à droite, ou Ctrl+Maj+L | changer de langage ; un texte sans nom est en Markdown |
| Ctrl+E | Markdown mis en forme ou brut (la ligne du curseur est toujours brute) |
| Souris | clic, glisser, double-clic (mot), triple-clic (ligne), Maj+clic, molette ; clic sur le titre : nom ou chemin complet |

- `doc.blood` : le texte et l'historique, sans rien du terminal.
- `colours.blood` : la coloration, dont celle du Markdown.
- `pictures.blood` : les images sous le texte (Kitty et Ghostty).
- `menus.blood` : la barre de menus, l'ouverture de fichiers, les récents et l'aide.
- `markdown.blood` : l'aide à l'écriture du Markdown et le menu d'insertion.
- `editor.blood` : les touches et le dessin.
- `main.blood` : la boucle du terminal.

Couleurs de la fenêtre (`window/kitty.conf`) reprises de blood-lang.org. Dans un autre terminal, bled suit le rouge et les couleurs de ce terminal.

Les 10 derniers fichiers ouverts, avec la place du curseur, sont notés dans `~/.local/state/bled/recents`. « Effacer cette liste » (Ctrl+R) la vide.

Le sous-menu Affichage, Infos place les infos (position et langage) en haut, en bas ou nulle part, et montre ou non la ligne, le total de lignes, la colonne et le langage. « Langue de l'interface » passe bled en anglais ou en français ; sans choix, bled suit la langue du système. Tout est noté dans `~/.config/bled/config`.
