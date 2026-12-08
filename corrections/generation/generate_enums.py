"""Démo du matin (bloc 2) : génération de code à partir de données (l'équivalent Python de T4).

Génère app/enums.py à partir de data/enums.json.
Usage, depuis la racine du Starter Kit :
    python corrections/generation/generate_enums.py
Puis ajouter un statut "blocked" dans data/enums.json et relancer : enums.py suit tout seul.
"""

import json
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

TEMPLATES = Path(__file__).parent / "templates"


def main(project_root: Path) -> None:
    enums = json.loads((project_root / "data" / "enums.json").read_text(encoding="utf-8"))
    env = Environment(loader=FileSystemLoader(TEMPLATES), keep_trailing_newline=True)
    code = env.get_template("enums.py.j2").render(enums=enums)
    target = project_root / "app" / "enums.py"
    target.write_text(code.rstrip() + "\n", encoding="utf-8")
    print(f"{target} généré ({sum(len(members) for members in enums.values())} valeurs).")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd())
