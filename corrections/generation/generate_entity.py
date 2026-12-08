"""Solution de la mission 1, étape 3 : générer une entité CRUD sur le modèle de `tags`.

Usage, depuis la racine du Starter Kit :
    python corrections/generation/generate_entity.py project projects Projet \
        "name:required" "description" "color=#888888"

Le script crée le routeur et les tests, ajoute les schémas et la table,
et branche le routeur dans app/main.py. Il refuse d'écraser un fichier existant.
"""

import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

TEMPLATES = Path(__file__).parent / "templates"


def parse_field(spec: str) -> dict:
    name, _, default = spec.partition("=")
    required = name.endswith(":required")
    return {"name": name.removesuffix(":required"), "required": required, "default": default}


def main(root: Path, name: str, plural: str, label: str, specs: list[str]) -> None:
    fields = [parse_field(spec) for spec in specs]
    if not any(field["name"] == "name" and field["required"] for field in fields):
        sys.exit("L'entité doit avoir un champ name:required (utilisé pour le tri et l'unicité).")
    context = {
        "name": name,
        "Name": name.capitalize(),
        "plural": plural,
        "label": label,
        "fields": fields,
    }
    env = Environment(loader=FileSystemLoader(TEMPLATES), keep_trailing_newline=True)

    router_path = root / "app" / "routers" / f"{plural}.py"
    test_path = root / "tests" / f"test_{plural}.py"
    for path in (router_path, test_path):
        if path.exists():
            sys.exit(f"{path} existe déjà : rien n'a été modifié.")

    router_path.write_text(env.get_template("router.py.j2").render(context), encoding="utf-8")
    test_path.write_text(env.get_template("test.py.j2").render(context), encoding="utf-8")

    schemas = root / "app" / "schemas.py"
    schemas.write_text(
        schemas.read_text(encoding="utf-8").rstrip()
        + "\n"
        + env.get_template("schemas.py.j2").render(context).rstrip()
        + "\n",
        encoding="utf-8",
    )

    columns = ",\n".join(
        f"    {field['name']} TEXT"
        + (" NOT NULL UNIQUE" if field["name"] == "name" else "")
        + (f" DEFAULT '{field['default']}'" if field["default"] else "")
        for field in fields
    )
    table = (
        f"\nCREATE TABLE IF NOT EXISTS {plural} (\n"
        f"    id INTEGER PRIMARY KEY AUTOINCREMENT,\n{columns}\n);\n"
    )
    db = root / "app" / "db.py"
    db_code = db.read_text(encoding="utf-8")
    db.write_text(
        db_code.replace('\n"""\n\n\ndef connect', table + '"""\n\n\ndef connect', 1),
        encoding="utf-8",
    )

    main_py = root / "app" / "main.py"
    main_code = main_py.read_text(encoding="utf-8")
    imports = main_code.split("from app.routers import ", 1)[1].split("\n", 1)[0]
    modules = sorted({*imports.split(", "), plural})
    main_code = main_code.replace(
        f"from app.routers import {imports}", f"from app.routers import {', '.join(modules)}"
    )
    include = f"\napp.include_router({plural}.router)\n\n\n@app.get"
    main_code = main_code.replace("\n\n\n@app.get", include, 1)
    main_py.write_text(main_code, encoding="utf-8")

    print(f"Entité {name} générée : {router_path.name}, {test_path.name}, schémas, table, routeur.")
    print("Lancer ensuite : ruff format . && pytest -q")


if __name__ == "__main__":
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    main(Path.cwd(), sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:])
