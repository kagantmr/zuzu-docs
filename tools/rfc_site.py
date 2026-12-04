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
CATEGORY_DISPLAY = {
    "standards-track": "Standards Track",
    "informational": "Informational",
    "process": "Process",
    "experimental": "Experimental",
}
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


def number_str(value) -> str:
    """Stringify a zuzu RFC number-like value, restoring zero-padding."""
    s = stringify(value)
    return s.zfill(4) if s.isdigit() else s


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
        number = number_str(zuzu.get("number"))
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
                "created": stringify(zuzu.get("created")),
                "updated": stringify(zuzu.get("updated")),
                "updates": [number_str(v) for v in (zuzu.get("updates") or [])],
                "obsoletes": [number_str(v) for v in (zuzu.get("obsoletes") or [])],
                "superseded_by": number_str(zuzu.get("superseded-by")) or None,
                "path": path,
            }
        )

    if errors:
        return [], errors
    return rfcs, []


def rfc_link(number: str, by_number: dict) -> str:
    target = by_number.get(number)
    label = f"zuzu RFC {number}"
    if target:
        label += f' ("{target["title"]}")'
    return f'<a href="/rfc/{number}/">{html.escape(label)}</a>'


def render_topbar(rfc: dict | None) -> str:
    links = ['<a href="/2.x/">Documentation</a>']
    if rfc is not None:
        number = rfc["number"]
        links.append(f'<a href="/rfc/{number}/{number}.txt">.txt</a>')
        links.append(f'<a href="/rfc/{number}/{number}.pdf">.pdf</a>')
    return (
        '<header class="zz-topbar">'
        '<a class="zz-topbar-brand" href="/rfc/">'
        '<img src="/rfc/favicon.png" alt="">zuzu RFCs</a>'
        '<nav class="zz-topbar-links">' + "".join(links) + "</nav>"
        "</header>"
    )


def render_rfc_number(rfc: dict) -> str:
    return f'<p class="zz-rfc-number">zuzu RFC {rfc["number"]}</p>'


def render_errata(errata_path: Path) -> str:
    if not errata_path.exists():
        return ""
    body = markdown.markdown(errata_path.read_text())
    return f'<section class="zz-errata"><h2>Errata</h2>{body}</section>'


def render_meta(rfc: dict, by_number: dict) -> str:
    items = [
        ("Category", html.escape(CATEGORY_DISPLAY[rfc["category"]])),
        ("Status", html.escape(rfc["status"])),
    ]
    if rfc["release"]:
        items.append(("Release", html.escape(rfc["release"])))
    if rfc["created"]:
        items.append(("Created", html.escape(rfc["created"])))
    if rfc["updated"]:
        items.append(("Updated", html.escape(rfc["updated"])))
    if rfc["updates"]:
        items.append(
            ("Updates", ", ".join(rfc_link(n, by_number) for n in rfc["updates"]))
        )
    if rfc["obsoletes"]:
        items.append(
            ("Obsoletes", ", ".join(rfc_link(n, by_number) for n in rfc["obsoletes"]))
        )
    if rfc["superseded_by"]:
        items.append(("Superseded by", rfc_link(rfc["superseded_by"], by_number)))
    chips = "".join(f"<li><strong>{label}</strong>{value}</li>" for label, value in items)
    return f'<ul class="zz-meta">{chips}</ul>'


def render_banner(rfc: dict, by_number: dict) -> str:
    if rfc["status"] not in BANNER_STATUSES:
        return ""
    message = f"This RFC's status is <strong>{html.escape(rfc['status'])}</strong>."
    if rfc["status"] == "Superseded" and rfc["superseded_by"]:
        message += f" It is superseded by {rfc_link(rfc['superseded_by'], by_number)}."
    return f'<div class="zz-status-banner">{message}</div>'


def annotate_html(html_path: Path, rfc: dict, by_number: dict, errata_path: Path) -> None:
    text = html_path.read_text()

    text = re.sub(
        r"<title>.*?</title>",
        f'<title>{html.escape("zuzu RFC " + rfc["number"] + ": " + rfc["title"])}</title>',
        text,
        count=1,
        flags=re.S,
    )

    text = text.replace(
        "</head>", '<link rel="stylesheet" href="/rfc/site.css"></head>', 1
    )

    # xml2rfc reserves space for the floating table of contents with
    # asymmetric padding on <body> (see rfc/site.css), which would stop the
    # full-bleed top bar from centering correctly. Wrapping everything after
    # the top bar in .zz-content lets that padding move there instead, so
    # <body> itself stays full-width and symmetric.
    text = re.sub(
        r"<body[^>]*>",
        lambda m: m.group(0) + render_topbar(rfc) + '<div class="zz-content">',
        text,
        count=1,
    )
    text = text.replace("</body>", "</div></body>", 1)

    match = re.search(r"<h1[^>]*>.*?</h1>", text, re.S)
    if not match:
        raise RfcError(f"{html_path}: could not find the <h1> title to annotate")
    after = (
        render_banner(rfc, by_number)
        + render_meta(rfc, by_number)
        + render_errata(errata_path)
    )
    text = text[: match.start()] + render_rfc_number(rfc) + text[match.start() : match.end()] + after + text[match.end() :]

    html_path.write_text(text)


def write_index(site_dir: Path, rfcs: list) -> None:
    rows = []
    for rfc in sorted(rfcs, key=lambda r: r["number"], reverse=True):
        number = rfc["number"]
        rows.append(
            "<tr>"
            f'<td><a href="/rfc/{number}/">{number}</a></td>'
            f'<td><a href="/rfc/{number}/">{html.escape(rfc["title"])}</a></td>'
            f"<td>{html.escape(CATEGORY_DISPLAY[rfc['category']])}</td>"
            f'<td><span class="zz-status">{html.escape(rfc["status"])}</span></td>'
            f"<td>{html.escape(rfc['release'])}</td>"
            f"<td>{html.escape(rfc['updated'])}</td>"
            f'<td><a href="/rfc/{number}/{number}.txt">.txt</a> '
            f'<a href="/rfc/{number}/{number}.pdf">.pdf</a></td>'
            "</tr>"
        )
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>zuzu RFCs</title>
<link rel="stylesheet" href="/rfc/site.css">
</head>
<body>
{render_topbar(None)}
<div class="zz-index">
<h1>zuzu RFCs</h1>
<p class="zz-index-intro">zuzu RFCs record the design of the zuzu microkernel; see
<a href="/rfc/0000/">zuzu RFC 0000</a> for what a zuzu RFC is and how this list is
built.</p>
<table>
<thead><tr><th>Number</th><th>Title</th><th>Category</th><th>Status</th><th>Release</th><th>Updated</th><th></th></tr></thead>
<tbody>
{"".join(rows)}
</tbody>
</table>
</div>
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
