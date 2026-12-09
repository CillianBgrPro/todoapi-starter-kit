"""Générateur d'entité sur le modèle de tags (mission 1, étape 3, partie B).

Usage, depuis la racine du projet :
    python generation/generate.py project projects Project

Les trois arguments remplissent les trous des templates de generation/templates/ :
    {{ name }}   → project    (singulier, minuscules)
    {{ plural }} → projects   (pluriel, minuscules)
    {{ Name }}   → Project    (singulier, avec majuscule : noms de classes)
    {{ id_path }} → {project_id}  (paramètre de route, calculé à partir du singulier)

Le script crée le routeur et les tests, ajoute les schémas et la table,
puis branche le routeur dans app/main.py.
"""

import sys
from pathlib import Path

from jinja2 import Template

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = Path(__file__).resolve().parent / "templates"


def render(template_name: str, values: dict) -> str:
    """Lit un template et remplace ses trous {{ ... }} par les valeurs données."""
    path = TEMPLATES / template_name
    if not path.exists():
        sys.exit(f"Template manquant : {path.relative_to(ROOT)} (voir MISSIONS.md).")
    text = path.read_text(encoding="utf-8")
    # TODO 1 : créer un Template Jinja2 à partir de `text`, le remplir avec `values`
    #          et renvoyer le résultat. Une seule ligne suffit (voir MISSIONS.md).
    raise NotImplementedError("TODO 1 : compléter la fonction render()")


def write_new_file(path: Path, content: str) -> None:
    """Crée un fichier, sans jamais écraser un fichier existant."""
    if path.exists():
        sys.exit(f"{path.relative_to(ROOT)} existe déjà : rien n'a été écrasé.")
    path.write_text(content, encoding="utf-8")
    print(f"créé    : {path.relative_to(ROOT)}")


def append_to_file(path: Path, content: str) -> None:
    """Ajoute du texte à la fin d'un fichier existant."""
    with path.open("a", encoding="utf-8") as file:
        file.write(content)
    print(f"modifié : {path.relative_to(ROOT)}")


def add_table(values: dict) -> None:
    """Ajoute la création de la table dans le SCHEMA de app/db.py."""
    db = ROOT / "app" / "db.py"
    code = db.read_text(encoding="utf-8")
    if f"CREATE TABLE IF NOT EXISTS {values['plural']} " in code:
        return
    table = render("table.sql.j2", values)
    db.write_text(code.replace('\n"""\n', table + '"""\n', 1), encoding="utf-8")
    print(f"modifié : {db.relative_to(ROOT)}")


def register_router(plural: str) -> None:
    """Importe le nouveau routeur et le branche dans app/main.py."""
    main = ROOT / "app" / "main.py"
    code = main.read_text(encoding="utf-8")
    imports = code.split("from app.routers import ", 1)[1].split("\n", 1)[0]
    if plural in imports.split(", "):
        return
    modules = ", ".join(sorted([*imports.split(", "), plural]))
    code = code.replace(f"from app.routers import {imports}", f"from app.routers import {modules}")
    code = code.replace(
        "app.include_router(tags.router)\n",
        f"app.include_router(tags.router)\napp.include_router({plural}.router)\n",
    )
    main.write_text(code, encoding="utf-8")
    print(f"modifié : {main.relative_to(ROOT)}")


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit("Usage : python generation/generate.py project projects Project")
    name, plural, class_name = sys.argv[1:]
    values = {
        "name": name,
        "plural": plural,
        "Name": class_name,
        # Les accolades de FastAPI ({project_id}) se confondraient avec celles de Jinja2 :
        # on les fabrique ici plutôt que de les écrire dans le template.
        "id_path": "{" + name + "_id}",
    }

    # 1. Remplir tous les templates d'abord : s'il en manque un, rien n'est écrit.
    router = render("router.py.j2", values)
    tests = render("test.py.j2", values)
    schemas = render("schemas.py.j2", values)

    # 2. Écrire les fichiers.
    write_new_file(ROOT / "app" / "routers" / f"{plural}.py", router)
    # TODO 2 : sur le modèle de la ligne au-dessus, écrire `tests` dans tests/test_{plural}.py.

    append_to_file(ROOT / "app" / "schemas.py", schemas)
    add_table(values)
    register_router(plural)
    print("Terminé. Lancez maintenant : ruff format . && pytest -q")


if __name__ == "__main__":
    main()
