"""
Academic Research Workbench — CLI tools for daily workflow.

Usage:
  python main.py report daily|weekly|monthly    Create a report from template
  python main.py direction add <name> <label>   Register and scaffold a new direction
  python main.py direction list                 List registered directions
  python main.py paper add <direction> <key>    Scaffold a paper entry in a direction
"""

import argparse
import os
import shutil
from datetime import date, datetime

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.join(PROJECT_ROOT, "_templates")
REPORTS = os.path.join(PROJECT_ROOT, "_reports")
EXAMPLE = os.path.join(PROJECT_ROOT, "_example")


def fill_template(template_path: str, variables: dict) -> str:
    with open(template_path, "r", encoding="utf-8") as f:
        content = f.read()
    for key, value in variables.items():
        content = content.replace("{{" + key + "}}", value)
    return content


def cmd_report(report_type: str) -> None:
    today = date.today()
    iso = today.isoformat()
    year = str(today.year)
    week = today.strftime("W%W")
    month = today.strftime("%Y-%m")

    if report_type == "daily":
        template_file = "daily-report.md"
        rel_path = f"daily/{year}/{iso}.md"
        variables = {"DATE": iso}
    elif report_type == "weekly":
        template_file = "weekly-report.md"
        rel_path = f"weekly/{year}/{year}-{week}.md"
        # ISO week start (Monday)
        monday = today.replace()  # placeholder, not accurate
        variables = {"WEEK": week, "START_DATE": "", "END_DATE": ""}
    elif report_type == "monthly":
        template_file = "monthly-report.md"
        rel_path = f"monthly/{year}/{month}.md"
        variables = {"MONTH": month}
    else:
        print(f"Unknown report type: {report_type}")
        return

    dest = os.path.join(REPORTS, rel_path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)

    if os.path.exists(dest):
        print(f"Already exists: {dest}")
        return

    content = fill_template(os.path.join(TEMPLATES, template_file), variables)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created: {dest}")


def cmd_direction_add(name: str, label: str) -> None:
    dest = os.path.join(PROJECT_ROOT, name)
    if os.path.exists(dest):
        print(f"Direction already exists: {dest}")
        return

    # Copy _example skeleton
    shutil.copytree(EXAMPLE, dest)

    # Fill README and _index.yaml
    today = date.today().isoformat()
    for fname in ["README.md", "_index.yaml"]:
        fpath = os.path.join(dest, fname)
        content = fill_template(fpath, {"DIRECTION": name, "DATE": today, "LABEL": label})
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)

    print(f"Scaffolded direction '{name}' ({label}) at {dest}")
    print(f"  Next: edit {name}/README.md and update config/directions.yaml")


def cmd_direction_list() -> None:
    # List all top-level direction directories (not starting with _ or .)
    dirs = []
    for entry in os.listdir(PROJECT_ROOT):
        full = os.path.join(PROJECT_ROOT, entry)
        if os.path.isdir(full) and not entry.startswith("_") and not entry.startswith("."):
            index_file = os.path.join(full, "_index.yaml")
            paper_count = 0
            if os.path.exists(index_file):
                with open(index_file, "r", encoding="utf-8") as f:
                    paper_count = f.read().count("\n  - key:")
            dirs.append((entry, paper_count))
    if dirs:
        print(f"{'Direction':<20} {'Papers':>6}")
        print("-" * 28)
        for name, count in dirs:
            print(f"{name:<20} {count:>6}")
    else:
        print("No directions found. Use 'direction add' to create one.")


def cmd_paper_add(direction: str, key: str) -> None:
    direction_dir = os.path.join(PROJECT_ROOT, direction)
    if not os.path.exists(direction_dir):
        print(f"Direction '{direction}' not found. Create it first with 'direction add'.")
        return

    today = date.today()
    iso = today.isoformat()
    year = str(today.year)
    month = today.strftime("%m")
    dir_name = f"{iso}-{key}"

    paper_dir = os.path.join(direction_dir, "papers", year, month, dir_name)
    if os.path.exists(paper_dir):
        print(f"Paper entry already exists: {paper_dir}")
        return

    os.makedirs(paper_dir, exist_ok=True)

    # Create notes.md from template
    notes = fill_template(
        os.path.join(TEMPLATES, "paper-notes.md"),
        {"TITLE": key, "DATE": iso, "DIRECTION": direction,
         "AUTHORS": "", "YEAR": "", "VENUE": "", "PAPER_KEY": key},
    )
    with open(os.path.join(paper_dir, "notes.md"), "w", encoding="utf-8") as f:
        f.write(notes)

    # Create empty bibtex.bib
    with open(os.path.join(paper_dir, "bibtex.bib"), "w", encoding="utf-8") as f:
        f.write(f"@article{{{key},\n  title   = {{}},\n  author  = {{}},\n  year    = {{}},\n  journal = {{}},\n}}\n")

    print(f"Scaffolded paper entry: {paper_dir}")
    print(f"  Next: edit {paper_dir}/notes.md and add to {direction}/_index.yaml")
    print(f"  Put PDF at: papers/{key}.pdf")


def main():
    parser = argparse.ArgumentParser(description="Academic Research Workbench")
    sub = parser.add_subparsers(dest="command", required=True)

    # report
    p_report = sub.add_parser("report", help="Create a report from template")
    p_report.add_argument("type", choices=["daily", "weekly", "monthly"])

    # direction
    p_dir = sub.add_parser("direction", help="Manage research directions")
    p_dir_sub = p_dir.add_subparsers(dest="subcommand", required=True)
    p_dir_add = p_dir_sub.add_parser("add", help="Scaffold a new direction")
    p_dir_add.add_argument("name")
    p_dir_add.add_argument("label")
    p_dir_sub.add_parser("list", help="List registered directions")

    # paper
    p_paper = sub.add_parser("paper", help="Manage paper entries")
    p_paper_sub = p_paper.add_subparsers(dest="subcommand", required=True)
    p_paper_add = p_paper_sub.add_parser("add", help="Scaffold a paper entry")
    p_paper_add.add_argument("direction")
    p_paper_add.add_argument("key")

    args = parser.parse_args()

    if args.command == "report":
        cmd_report(args.type)
    elif args.command == "direction":
        if args.subcommand == "add":
            cmd_direction_add(args.name, args.label)
        elif args.subcommand == "list":
            cmd_direction_list()
    elif args.command == "paper":
        if args.subcommand == "add":
            cmd_paper_add(args.direction, args.key)


if __name__ == "__main__":
    main()
