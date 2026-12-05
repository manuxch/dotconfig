from pathlib import Path
from cobib.config import config

config.database.file = Path("~/Nextcloud2/papers/papers.yaml").expanduser()
config.database.format.default_file_location = Path("~/Nextcloud2/papers/pdfs").expanduser()
config.database.format.label_default = "{unidecode(author[0].last).lower()}{year}"
config.commands.open.command = "okular"

