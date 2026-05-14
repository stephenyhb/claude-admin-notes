import json
import sys
from pathlib import Path
from datetime import datetime

DB_FILE = Path("notes.json")


def load_notes():
    if not DB_FILE.exists():
        return []
    with DB_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_notes(notes):
    with DB_FILE.open("w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)


def add_note(title, text):
    notes = load_notes()
    note = {
        "id": len(notes) + 1,
        "title": title,
        "text": text,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    notes.append(note)
    save_notes(notes)
    print(f"Added note #{note['id']}")


def list_notes():
    notes = load_notes()
    if not notes:
        print("No notes yet.")
        return

    for note in notes:
        print(f"{note['id']}. {note['title']} - {note['text']}")


def search_notes(keyword):
    notes = load_notes()
    keyword_lower = keyword.lower()

    results = [
        note for note in notes
        if keyword_lower in note["title"].lower() or keyword_lower in note["text"].lower()
    ]

    if not results:
        print("No matching notes.")
        return

    for note in results:
        print(f"{note['id']}. {note['title']} - {note['text']}")


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python admin_notes.py add <title> <text>")
        print("  python admin_notes.py list")
        print("  python admin_notes.py search <keyword>")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 4:
            print("Usage: python admin_notes.py add <title> <text>")
            return
        add_note(sys.argv[2], sys.argv[3])

    elif command == "list":
        list_notes()

    elif command == "search":
        if len(sys.argv) < 3:
            print("Usage: python admin_notes.py search <keyword>")
            return
        search_notes(sys.argv[2])

    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
