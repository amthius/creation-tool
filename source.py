import os
import sys
import json
import subprocess

DRIVE_LETTER = "X:"
SIZE = "1024M"
DEFAULT_PROJECT_NAME = "studio"

def run(cmd):
    print(f"▶ Running: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def ram_disk_exists():
    return os.path.exists(DRIVE_LETTER + "\\")

def create_ram_disk():
    run([
        "imdisk", "-a",
        "-t", "vm",
        "-s", SIZE,
        "-m", DRIVE_LETTER,
        "-p", "/fs:ntfs /q /y"
    ])

def main():
    project_name = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PROJECT_NAME

    if not ram_disk_exists():
        print("▶ Creating RAM disk...")
        create_ram_disk()
    else:
        print("▶ RAM disk already exists, skipping creation")

    base_dir = os.path.join(DRIVE_LETTER + "\\", project_name)
    src_dir = os.path.join(base_dir, "src")

    folders = [
        os.path.join(src_dir, "Shared"),
        os.path.join(src_dir, "Server"),
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    project = {
        "name": project_name,
        "tree": {
            "$className": "DataModel",
            "ReplicatedStorage": {
                "$path": "src/Shared"
            },
            "ServerScriptService": {
                "$path": "src/Server"
            }
        }
    }

    project_file = os.path.join(base_dir, "default.project.json")
    with open(project_file, "w", encoding="utf-8") as f:
        json.dump(project, f, indent=2)

    luarc_file = os.path.join(base_dir, ".luaurc")
    with open(luarc_file, "w", encoding="utf-8") as f:
        json.dump({ "languageMode": "strict" }, f, indent=2)

    print("▶ Project initialized")

if __name__ == "__main__":
    main()
