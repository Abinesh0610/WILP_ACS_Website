import json
from pathlib import Path
from urllib.parse import quote


PROJECT_ROOT = Path(__file__).resolve().parent
RESOURCE_ROOT = PROJECT_ROOT / "resources"
RESOURCE_GROUPS = {
    "ACS": "acs",
    "ACE": "ace",
    "Guides": "guides",
}


def get_resource_groups():
    groups = {}
    for label, folder_name in RESOURCE_GROUPS.items():
        folder = RESOURCE_ROOT / folder_name
        if not folder.is_dir():
            raise FileNotFoundError(f"Missing resource folder: {folder}")

        files = []
        for path in folder.rglob("*"):
            if not path.is_file() or path.is_symlink():
                continue

            relative_path = path.relative_to(PROJECT_ROOT).as_posix()
            suffix = path.suffix.lstrip(".").upper()
            files.append(
                {
                    "name": path.name,
                    "type": suffix or "FILE",
                    "url": "/" + quote(relative_path, safe="/"),
                }
            )

        groups[label] = sorted(
            files,
            key=lambda item: (
                item["name"].casefold() != "intro_acs.pptx" if label == "ACS" else False,
                item["name"].casefold(),
                item["url"].casefold(),
            ),
        )

    return groups


def get_resource_json():
    return json.dumps(get_resource_groups(), ensure_ascii=False).encode("utf-8")
