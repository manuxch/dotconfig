from pathlib import Path
from cobib.config import config

# 1. Base de datos YAML en Nextcloud (contiene metadatos, ruta al PDF y tags)
config.database.file = Path("~/Nextcloud2/papers/library.yaml").expanduser()

# 2. Carpeta centralizada para PDFs
config.database.format.default_file_location = Path("~/Nextcloud2/papers/pdfs").expanduser()

# 3. Formato de clave BibTeX por defecto al importar por DOI/arXiv (ej. carlevaro2024)
config.database.format.label_default = "{unidecode(author[0].last).lower()}{year}"

# 4. Visor PDF al abrir desde consola o TUI (Okular o Zathura)
config.commands.open.command = "okular"

# Exporta automáticamente library.bib cada vez que cambia la base de datos
def actualizar_bib_maestro(event):
    bib_path = Path("~/Nextcloud2/papers/library.bib").expanduser()
    subprocess.run(["cobib", "export", "-b", str(bib_path)], check=False)

Event.PostAddCommand.subscribe(actualizar_bib_maestro)
Event.PostModifyCommand.subscribe(actualizar_bib_maestro)
Event.PostDeleteCommand.subscribe(actualizar_bib_maestro)
