import re
import sys
from pathlib import Path

def parse_tasks(markdown_text):
    tasks = []
    pattern = re.compile(r"^\s*[-*]\s+\[([ xX])\]\s+(.+)$")
    for line in markdown_text.splitlines():
        match = pattern.match(line)
        if match:
            status = "done" if match.group(1).lower() == "x" else "todo"
            content = match.group(2).strip()
            assignee_match = re.search(r"@(\w+)", content)
            due_match = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", content)
            tasks.append({
                "status": status,
                "task": content,
                "assignee": assignee_match.group(1) if assignee_match else None,
                "due_date": due_match.group(1) if due_match else None,
            })
    return tasks

def main():
    if len(sys.argv) < 2:
        print("Usage: python parser.py <file.md>")
        sys.exit(1)
    file_path = Path(sys.argv[1])
    if not file_path.exists():
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    tasks = parse_tasks(file_path.read_text(encoding="utf-8"))
    for t in tasks:
        mark = "[x]" if t["status"] == "done" else "[ ]"
        extra = []
        if t["assignee"]:
            extra.append(f"Assignee: @{t['assignee']}")
        if t["due_date"]:
            extra.append(f"Due: {t['due_date']}")
        suffix = f" ({', '.join(extra)})" if extra else ""
        print(f"{mark} {t['task']}{suffix}")

if __name__ == "__main__":
    main()
