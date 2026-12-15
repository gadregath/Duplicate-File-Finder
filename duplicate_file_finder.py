from pathlib import Path
import hashlib

folder = Path(input("Directory path: "))

hashes = {}
duplicated_hashes = {}

for item in folder.rglob("*"):
    if item.is_file():
        with open(item, "rb") as f:
            digested_item = hashlib.file_digest(f, "sha256")
            hashes[str(item)] = digested_item.hexdigest()