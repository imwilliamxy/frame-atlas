"""Query the Frame Atlas data shared with the static website."""

import argparse
import json
import sys
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parent.parent / "references" / "atlas.js"
ATLAS_SITE = "https://lhlgithub.github.io/frame-atlas/"


def load_catalog():
    declaration, _, payload = DATA_PATH.read_text(encoding="utf-8").partition("=")
    if declaration.strip() != "const ATLAS":
        raise ValueError("Expected a const ATLAS declaration")
    return json.loads(payload.strip().rstrip(";"))


def summary(entry):
    return {
        "id": entry["id"],
        "name": entry["name"],
        "english_name": entry["en"],
        "category": entry["category"],
        "volume": int(entry["id"][0]),
        "keywords": entry["keys"],
        "caption": entry["caption"],
    }


def detail(entry):
    result = summary(entry)
    result.update(
        source_url=f"{ATLAS_SITE}#style-{entry['id']}",
        art_notes=entry["note"],
        palette=entry["colors"],
        style_prompt=entry["style"],
        frames=[
            {
                "number": index,
                "image_url": ATLAS_SITE + image["src"],
                "thumbnail_url": ATLAS_SITE + image["thumb"],
                "width": image["w"],
                "height": image["h"],
                "reconstruction_prompt": prompt,
            }
            for index, (image, prompt) in enumerate(
                zip(entry["images"], entry["scenes"]), start=1
            )
        ],
    )
    if entry["negative"]:
        result["motion_prompt"] = entry["video"]
        result["negative_prompt"] = entry["negative"]
    else:
        result["motion_suggestion"] = entry["video"]
    return result


def matches(entry, terms):
    searchable_fields = ("id", "name", "en", "category", "caption", "note", "style")
    search_text = " ".join(
        [entry[field] for field in searchable_fields]
        + entry["keys"]
        + entry["colors"]
        + entry["scenes"]
    ).casefold()
    return all(term in search_text for term in terms)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    list_command = commands.add_parser("list", help="List style summaries")
    search_command = commands.add_parser("search", help="Search style summaries")
    search_command.add_argument("query", nargs="+", help="Chinese or English keywords")
    for command in (list_command, search_command):
        command.add_argument("--volume", choices=("1", "2"))
        command.add_argument("--category", help="Exact category name from the catalog")
    show_command = commands.add_parser("show", help="Show a style by ID")
    show_command.add_argument("id", help="Style ID from list or search")
    args = parser.parse_args()

    try:
        entries = load_catalog()
    except (OSError, ValueError) as error:
        parser.exit(1, f"Unable to read the Frame Atlas catalog: {error}\n")

    if args.command == "show":
        entry = next((item for item in entries if item["id"] == args.id), None)
        if entry is None:
            show_command.error(
                f"Unknown style ID: {args.id}. Use list or search to find an ID."
            )
        result = detail(entry)
    else:
        terms = " ".join(getattr(args, "query", [])).casefold().split()
        result = [
            summary(entry)
            for entry in entries
            if (args.volume is None or entry["id"].startswith(args.volume))
            and (args.category is None or entry["category"] == args.category)
            and (not terms or matches(entry, terms))
        ]

    output = json.dumps(result, ensure_ascii=False, indent=2)
    sys.stdout.buffer.write((output + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
