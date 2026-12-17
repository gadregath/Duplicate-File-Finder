from pathlib import Path
import hashlib
import sys

folder = Path(input("Directory path: "))

if not folder.is_dir():
    print("Invalid path")
    sys.exit(1)

hashes = {}
duplicated_hashes = {}

for item in folder.rglob("*"):
    if item.is_file():
        with open(item, "rb") as f:
            digested_item = hashlib.file_digest(f, "sha256")
            hashes[str(item)] = digested_item.hexdigest()

hashes_dict = {}
for key, value in hashes.items():
    if value not in hashes_dict:
        hashes_dict[value] = [key]    
    else:
        hashes_dict[value].append(key)
        
for key, value in hashes_dict.items():
    if len(value) > 1:
        duplicated_hashes[key] = value
    
for item in duplicated_hashes.values():
    for element in item:
        print(Path(element).name)
