#!/usr/bin/env python3
"""Build the zuzu RFC index and annotate RFC pages from their "zuzu:" front matter.

Run after kramdown-rfc/xml2rfc have produced _site/rfc/NNNN/index.html for every
RFC. See rfc/0000-zuzu-rfc-process.md, "Front Matter" and "Publication".
"""

import argparse
import datetime
import html
import re
import sys
from pathlib import Path

import markdown
import yaml

VALID_CATEGORIES = {"standards-track", "informational", "process", "experimental"}
VALID_STATUSES = {
    "Draft",
    "Proposed",
    "Accepted",
    "Final",
    "Rejected",
    "Withdrawn",
    "Superseded",
}
BANNER_STATUSES = {"Superseded", "Rejected", "Withdrawn"}


class RfcError(Exception):
    pass


class _FrontMatterLoader(yaml.SafeLoader):
    """A SafeLoader that never guesses legacy YAML 1.1 octal/leading-zero ints.

    PyYAML's default int resolver treats "0010" as octal 8 and "0100" as 64,
    which would silently corrupt zero-padded RFC numbers such as
    "zuzu.number: 0010" or "zuzu.superseded-by: 0100". Replacing the int
    resolver with a strict decimal-only pattern makes any leading-zero
    field come back as the string it was written as.
    """


_FrontMatterLoader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:int"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
_FrontMatterLoader.add_implicit_resolver(
    "tag:yaml.org,2002:int",
    re.compile(r"^[-+]?(0|[1-9][0-9]*)$"),
    list("-+0123456789"),
)


def stringify(value) -> str:
    if value is None:
        return ""
    if isinstance(value, (datetime.date, datetime.datetime)):
        return value.isoformat()
    return str(value)


def load_front_matter(path: Path) -> dict:
    text = path.read_text()
    if not text.startswith("---\n"):
        raise RfcError(f"{path}: does not start with a YAML front matter block")
    end = text.find("\n---", 4)
    if end == -1:
        raise RfcError(f"{path}: unterminated YAML front matter block")
    raw = text[4:end]
    try:
        data = yaml.load(raw, Loader=_FrontMatterLoader)
    except yaml.YAMLError as exc:
        raise RfcError(f"{path}: invalid YAML front matter: {exc}") from exc
    if not isinstance(data, dict):
        raise RfcError(f"{path}: front matter is not a YAML mapping")
    zuzu = data.get("zuzu")
    if not isinstance(zuzu, dict):
        raise RfcError(f'{path}: missing "zuzu:" block ({{front-matter}})')
    return data


def load_rfcs(rfc_dir: Path):
    """Return (rfcs, errors). rfcs is [] if errors is non-empty."""
    rfcs = []
    errors = []
    for path in sorted(rfc_dir.glob("[0-9][0-9][0-9][0-9]-*.md")):
        try:
            data = load_front_matter(path)
        except RfcError as exc:
            errors.append(str(exc))
            continue

        zuzu = data["zuzu"]
        file_number = path.name.split("-", 1)[0]
        number = stringify(zuzu.get("number"))
        if number != file_number:
            errors.append(
                f'{path}: zuzu.number "{number}" does not match the filename '
                f'number "{file_number}"'
            )
            continue

        category = zuzu.get("category")
        if category not in VALID_CATEGORIES:
            errors.append(
                f'{path}: invalid zuzu.category "{category}", must be one of '
                + ", ".join(sorted(VALID_CATEGORIES))
            )
            continue

        status = zuzu.get("status")
        if status not in VALID_STATUSES:
            errors.append(
                f'{path}: invalid zuzu.status "{status}", must be one of '
                + ", ".join(sorted(VALID_STATUSES))
            )
            continue

        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"{path}: missing or empty title")
            continue

        rfcs.append(
            {
                "number": file_number,
                "title": title.strip(),
                "category": category,
                "status": status,
                "release": stringify(zuzu.get("release")),
                "superseded_by": stringify(zuzu.get("superseded-by")) or None,
                "path": path,
            }
        )

    if errors:
        return [], errors
    return rfcs, []


def render_errata(errata_path: Path) -> str:
    if not errata_path.exists():
        return ""
    body = markdown.markdown(errata_path.read_text())
    return (
        '<section id="zuzu-errata" '
        'style="margin:1.5em 0;padding:0.75em 1em;border:1px solid #888;'
        'border-radius:4px;">'
        "<h2>Errata</h2>"
        f"{body}"
        "</section>"
    )


def render_meta(rfc: dict) -> str:
    parts = [
        f"<strong>Category:</strong> {html.escape(rfc['category'])}",
        f"<strong>Status:</strong> {html.escape(rfc['status'])}",
    ]
    if rfc["release"]:
        parts.append(f"<strong>Release:</strong> {html.escape(rfc['release'])}")
    return (
        '<div id="zuzu-meta" '
        'style="margin:1em 0;padding:0.6em 1em;border:1px solid #888;'
        'border-radius:4px;font-size:0.95em;">'
        + " &nbsp;&nbsp; ".join(parts)
        + "</div>"
    )


def render_banner(rfc: dict, by_number: dict) -> str:
    if rfc["status"] not in BANNER_STATUSES:
        return ""
    message = f"This RFC's status is <strong>{html.escape(rfc['status'])}</strong>."
    if rfc["status"] == "Superseded" and rfc["superseded_by"]:
        target_number = rfc["superseded_by"]
        target = by_number.get(target_number)
        label = f"zuzu RFC {target_number}"
        if target:
            label += f' ("{target["title"]}")'
        message += (
            f' It is superseded by <a href="/rfc/{target_number}/">'
            f"{html.escape(label)}</a>."
        )
    return (
        '<div id="zuzu-status-banner" '
        'style="margin:1em 0;padding:0.75em 1em;background:#fff3cd;'
        'color:#664d03;border:1px solid #cc9900;border-radius:4px;">'
        f"{message}</div>"
    )


def annotate_html(html_path: Path, rfc: dict, by_number: dict, errata_path: Path) -> None:
    text = html_path.read_text()
    match = re.search(r"<h1[^>]*>.*?</h1>", text, re.S)
    if not match:
        raise RfcError(f"{html_path}: could not find the <h1> title to annotate")
    insertion = render_banner(rfc, by_number) + render_meta(rfc) + render_errata(errata_path)
    text = text[: match.end()] + insertion + text[match.end() :]
    html_path.write_text(text)


def write_index(site_dir: Path, rfcs: list) -> None:
    rows = []
    for rfc in sorted(rfcs, key=lambda r: r["number"], reverse=True):
        rows.append(
            "<tr>"
            f'<td><a href="/rfc/{rfc["number"]}/">{rfc["number"]}</a></td>'
            f'<td><a href="/rfc/{rfc["number"]}/">{html.escape(rfc["title"])}</a></td>'
            f"<td>{html.escape(rfc['category'])}</td>"
            f"<td>{html.escape(rfc['status'])}</td>"
            f"<td>{html.escape(rfc['release'])}</td>"
            f'<td><a href="/rfc/{rfc["number"]}/{rfc["number"]}.txt">.txt</a></td>'
            "</tr>"
        )
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>zuzu RFCs</title>
<style>
body {{ font-family: sans-serif; max-width: 60em; margin: 2em auto; padding: 0 1em; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #ccc; padding: 0.4em 0.6em; text-align: left; }}
th {{ background: #f0f0f0; }}
</style>
</head>
<body>
<h1>zuzu RFCs</h1>
<table>
<thead><tr><th>Number</th><th>Title</th><th>Category</th><th>Status</th><th>Release</th><th></th></tr></thead>
<tbody>
{"".join(rows)}
</tbody>
</table>
</body>
</html>
"""
    site_dir.mkdir(parents=True, exist_ok=True)
    (site_dir / "index.html").write_text(page)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rfc-dir", type=Path, default=Path("rfc"))
    parser.add_argument("--site-dir", type=Path, default=Path("_site/rfc"))
    args = parser.parse_args()

    rfcs, errors = load_rfcs(args.rfc_dir)
    if errors:
        for error in errors:
            print(f"rfc_site.py: error: {error}", file=sys.stderr)
        return 1

    by_number = {rfc["number"]: rfc for rfc in rfcs}

    for rfc in rfcs:
        html_path = args.site_dir / rfc["number"] / "index.html"
        if not html_path.exists():
            print(f"rfc_site.py: error: {html_path} does not exist", file=sys.stderr)
            return 1
        errata_path = args.rfc_dir / "errata" / f"{rfc['number']}.md"
        annotate_html(html_path, rfc, by_number, errata_path)

    write_index(args.site_dir, rfcs)
    return 0


if __name__ == "__main__":
    sys.exit(main())
