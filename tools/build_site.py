#!/usr/bin/env python3
"""Compile published pieces and stage the public website tree."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


ASSIGNMENT = re.compile(
    r'^\s*([A-Za-z][A-Za-z0-9_]*)\s*=\s*"((?:\\.|[^"\\])*)"'
)
PUBLISHED_NUMBER = re.compile(r"^[0-9]+$")
PIECE_PATH = re.compile(r"^(scores/[^/]+/[^/]+)(?:/|$)")
ZERO_SHA = re.compile(r"^0+$")

FULL_REBUILD_FILES = {
    "tools/build_site.py",
    ".github/workflows/deploy.yml",
}
INDEX_FILES = {
    "tools/logo.svg",
}
COMMENTARY_REBUILD_FILES = {
    "tools/ilf2iltex.py",
    "tools/template_begin.tex",
    "tools/template_end.tex",
}


VOICE_LETTERS = frozenset("SATBM")
PREVIEW_PAGE = 2
PREVIEW_DPI = 120


@dataclass(frozen=True)
class Piece:
    number: int
    directory: Path
    stem: str
    title: str
    composer: str
    commentary: bool
    language: str
    voices: str
    epoque: str

    @property
    def folder(self) -> str:
        return str(self.number)

    @property
    def key(self) -> str:
        return self.directory.resolve().relative_to(repo_root()).as_posix()


@dataclass(frozen=True)
class DeployPlan:
    mode: str
    skip: bool
    reason: str
    pieces: list[Piece]
    upload_folders: list[str]
    delete_folders: list[str]


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def parse_meta_text(text: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw_line in text.splitlines():
        line = raw_line.split("%", 1)[0]
        match = ASSIGNMENT.match(line)
        if match:
            values[match.group(1)] = match.group(2)
    return values


def parse_meta_ily(path: Path) -> dict[str, str]:
    return parse_meta_text(path.read_text(encoding="utf-8"))


def person_name(meta: dict[str, str], prefix: str) -> str:
    parts = [
        meta.get(f"{prefix}ChristianName", "").strip(),
        meta.get(f"{prefix}SurName", "").strip(),
    ]
    return " ".join(part for part in parts if part)


def catalogue_composer(meta: dict[str, str]) -> str:
    # The live catalogue lists the person who wrote the setting.
    return person_name(meta, "arranger") or person_name(meta, "composer")


def voice_count(instrumentation: str) -> str:
    count = sum(1 for char in instrumentation.upper() if char in VOICE_LETTERS)
    return str(count) if count else ""


def publishes_commentary(makefile_text: str) -> bool:
    # Piece 4 still has commentary.tex, but its Makefile publishes only the score.
    return "-sheet.pdf" in makefile_text


def run_git(args: list[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=repo_root(),
        capture_output=True,
        text=True,
        check=check,
    )


def git_commit_exists(sha: str) -> bool:
    if not sha or ZERO_SHA.fullmatch(sha):
        return False
    result = run_git(["cat-file", "-e", f"{sha}^{{commit}}"], check=False)
    return result.returncode == 0


def git_show(sha: str, path: str) -> str | None:
    result = run_git(["show", f"{sha}:{path}"], check=False)
    if result.returncode != 0:
        return None
    return result.stdout


def git_file_mode(sha: str, path: str) -> str | None:
    result = run_git(["ls-tree", sha, "--", path], check=False)
    if result.returncode != 0 or not result.stdout.strip():
        return None
    return result.stdout.split(None, 1)[0]


def makefile_text_at(sha: str | None, piece_dir: Path) -> str:
    makefile = piece_dir / "Makefile"
    if sha is None:
        if not makefile.is_file():
            raise SystemExit(f"Published piece is missing a Makefile: {piece_dir}")
        return makefile.read_text(encoding="utf-8")

    relative = piece_dir.resolve().relative_to(repo_root()).as_posix()
    makefile_rel = f"{relative}/Makefile"
    mode = git_file_mode(sha, makefile_rel)
    content = git_show(sha, makefile_rel)
    if mode is None or content is None:
        return ""
    if mode == "120000":
        target = os.path.normpath(f"{relative}/{content.strip()}")
        return git_show(sha, target) or ""
    return content


def piece_from_meta(
    meta: dict[str, str],
    piece_dir: Path,
    makefile_text: str,
    strict: bool,
) -> Piece | None:
    number_text = meta.get("noInNsusf", "").strip()
    if not PUBLISHED_NUMBER.fullmatch(number_text):
        return None

    title = meta.get("title", "").strip()
    composer = catalogue_composer(meta)
    if strict and (not title or not composer):
        raise SystemExit(f"Published piece is missing title or composer: {piece_dir}")

    return Piece(
        number=int(number_text),
        directory=piece_dir,
        stem=piece_dir.name,
        title=title,
        composer=composer,
        commentary=publishes_commentary(makefile_text),
        language=meta.get("language", "").strip(),
        voices=voice_count(meta.get("instrumentation", "")),
        epoque=meta.get("epoque", "").strip(),
    )


def discover_pieces(scores_dir: Path) -> list[Piece]:
    pieces: list[Piece] = []
    seen: dict[int, Path] = {}

    for meta_path in sorted(scores_dir.glob("*/*/meta.ily")):
        makefile_text = ""
        makefile = meta_path.parent / "Makefile"
        if makefile.is_file():
            makefile_text = makefile.read_text(encoding="utf-8")
        piece = piece_from_meta(
            parse_meta_ily(meta_path),
            meta_path.parent,
            makefile_text,
            strict=True,
        )
        if piece is None:
            continue
        if not makefile.is_file():
            raise SystemExit(f"Published piece is missing a Makefile: {piece.directory}")
        if piece.number in seen:
            raise SystemExit(
                f"Duplicate edition number {piece.number}: "
                f"{seen[piece.number]} and {piece.directory}"
            )
        seen[piece.number] = piece.directory
        pieces.append(piece)

    if not pieces:
        raise SystemExit(f"No published pieces found under {scores_dir}")
    return sorted(pieces, key=lambda piece: piece.number)


def discover_pieces_at(sha: str) -> list[Piece]:
    result = run_git(["ls-tree", "-r", "--name-only", sha, "--", "scores"])
    pieces: list[Piece] = []
    for path in result.stdout.splitlines():
        if not re.fullmatch(r"scores/[^/]+/[^/]+/meta\.ily", path):
            continue
        text = git_show(sha, path)
        if text is None:
            continue
        piece_dir = repo_root() / Path(path).parent
        piece = piece_from_meta(
            parse_meta_text(text),
            piece_dir,
            makefile_text_at(sha, piece_dir),
            strict=False,
        )
        if piece is not None:
            pieces.append(piece)
    return pieces


def changed_paths(since: str) -> list[str]:
    result = run_git(["diff", "--name-only", since, "HEAD"])
    return [line for line in result.stdout.splitlines() if line]


def requires_full_rebuild(paths: list[str]) -> bool:
    for path in paths:
        if path in FULL_REBUILD_FILES or path.startswith("include/"):
            return True
    return False


def plan_deployment(pieces: list[Piece], changed_from: str | None) -> DeployPlan:
    all_folders = [piece.folder for piece in pieces]
    if changed_from is None:
        return DeployPlan(
            mode="full",
            skip=False,
            reason="full site build",
            pieces=pieces,
            upload_folders=all_folders,
            delete_folders=[],
        )

    if not git_commit_exists(changed_from):
        return DeployPlan(
            mode="full",
            skip=False,
            reason=f"previous commit {changed_from} is unavailable",
            pieces=pieces,
            upload_folders=all_folders,
            delete_folders=[],
        )

    paths = changed_paths(changed_from)
    if requires_full_rebuild(paths):
        return DeployPlan(
            mode="full",
            skip=False,
            reason="shared compile or publish sources changed",
            pieces=pieces,
            upload_folders=all_folders,
            delete_folders=[],
        )

    previous = discover_pieces_at(changed_from)
    previous_by_key = {piece.key: piece for piece in previous}
    current_by_key = {piece.key: piece for piece in pieces}

    selected_keys: set[str] = set()
    for path in paths:
        match = PIECE_PATH.match(path)
        if match and match.group(1) in current_by_key:
            selected_keys.add(match.group(1))

    for key, piece in current_by_key.items():
        old = previous_by_key.get(key)
        if (
            old is None
            or old.number != piece.number
            or old.stem != piece.stem
            or old.commentary != piece.commentary
        ):
            selected_keys.add(key)

    if any(path in COMMENTARY_REBUILD_FILES for path in paths):
        for piece in pieces:
            if piece.commentary:
                selected_keys.add(piece.key)

    selected = [piece for piece in pieces if piece.key in selected_keys]
    current_numbers = {piece.folder for piece in pieces}
    previous_numbers = {piece.folder for piece in previous}
    delete_folders = sorted(previous_numbers - current_numbers, key=int)
    upload_folders = [piece.folder for piece in selected]
    index_changed = any(path in INDEX_FILES for path in paths)
    skip = not upload_folders and not delete_folders and not index_changed
    if skip:
        reason = "no published piece or catalogue files changed"
    elif selected:
        reason = "published pieces changed"
    elif index_changed and not delete_folders:
        reason = "catalogue page changed"
    else:
        reason = "published edition numbers changed"

    return DeployPlan(
        mode="incremental",
        skip=skip,
        reason=reason,
        pieces=selected,
        upload_folders=upload_folders,
        delete_folders=delete_folders,
    )


def require_docker() -> None:
    if shutil.which("docker") is None:
        raise SystemExit("Docker is required to compile the published edition")
    result = subprocess.run(
        ["docker", "info"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit("Docker is required to compile the published edition")


def compile_piece(piece: Piece) -> None:
    print(f"Compiling {piece.number}: {piece.stem}", flush=True)
    # The piece Makefiles use $(PWD) for the output name and Docker workdir.
    # Empty host-tool variables make those Makefiles use the edition images.
    env = os.environ.copy()
    env["PWD"] = str(piece.directory.resolve())
    docker_make = ["make", "LILYHOST=", "XELAHOST=", "GSHOST="]
    subprocess.run(["make", "clean"], cwd=piece.directory, env=env, check=True)
    subprocess.run(docker_make, cwd=piece.directory, env=env, check=True)


def expected_files(piece: Piece) -> list[str]:
    files = [f"{piece.stem}.pdf", f"{piece.stem}.zip"]
    if piece.commentary:
        files.extend(
            [
                f"{piece.stem}-sheet.pdf",
                f"{piece.stem}-commentary.pdf",
            ]
        )
    return files


def sheet_pdf_path(piece: Piece) -> Path:
    name = f"{piece.stem}-sheet.pdf" if piece.commentary else f"{piece.stem}.pdf"
    return piece.directory / name


def render_preview_page(pdf: Path, destination: Path, page: int) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        destination.unlink()

    pdftoppm = shutil.which("pdftoppm")
    if pdftoppm:
        subprocess.run(
            [
                pdftoppm,
                "-png",
                "-f",
                str(page),
                "-l",
                str(page),
                "-r",
                str(PREVIEW_DPI),
                "-singlefile",
                str(pdf),
                str(destination.with_suffix("")),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True,
        )
    else:
        ghostscript = shutil.which("gs")
        if ghostscript is None:
            raise SystemExit(
                "pdftoppm or Ghostscript is required to render catalogue previews"
            )
        subprocess.run(
            [
                ghostscript,
                "-dSAFER",
                "-dBATCH",
                "-dNOPAUSE",
                "-dQUIET",
                f"-dFirstPage={page}",
                f"-dLastPage={page}",
                "-sDEVICE=png16m",
                f"-r{PREVIEW_DPI}",
                f"-sOutputFile={destination}",
                str(pdf),
            ],
            check=True,
        )

    if not destination.is_file():
        raise RuntimeError(f"Preview was not written: {destination}")
    destination.chmod(0o644)


def render_piece_preview(piece: Piece, destination: Path, strict: bool) -> bool:
    pdf = sheet_pdf_path(piece)
    if not pdf.is_file():
        message = f"Sheet PDF missing for preview of {piece.stem}: {pdf.name}"
        if strict:
            raise SystemExit(message)
        print(message, file=sys.stderr, flush=True)
        if destination.exists():
            destination.unlink()
        return False

    try:
        render_preview_page(pdf, destination, PREVIEW_PAGE)
    except (subprocess.CalledProcessError, RuntimeError):
        try:
            render_preview_page(pdf, destination, 1)
        except (subprocess.CalledProcessError, RuntimeError) as exc:
            message = f"Could not render preview for {piece.stem}: {exc}"
            if strict:
                raise SystemExit(message) from exc
            print(message, file=sys.stderr, flush=True)
            if destination.exists():
                destination.unlink()
            return False
    return True


def stage_piece(piece: Piece, output_dir: Path) -> None:
    missing = [
        name for name in expected_files(piece) if not (piece.directory / name).is_file()
    ]
    if missing:
        raise SystemExit(
            f"Compiled files missing for {piece.stem}: {', '.join(missing)}"
        )

    target = output_dir / piece.folder
    target.mkdir(parents=True, exist_ok=True)
    for name in expected_files(piece):
        destination = target / name
        shutil.copy2(piece.directory / name, destination)
        destination.chmod(0o644)
    render_piece_preview(piece, target / "preview.png", strict=True)
    target.chmod(0o755)


def escape_text(value: str) -> str:
    return html.escape(value, quote=False)


def escape_attr(value: str) -> str:
    return html.escape(value, quote=True)


PAGE_STYLE = """
        :root {
            --burgundy: #800032;
            --text: #222;
            --muted: #555;
            --line: #e4d5db;
            --paper: #fff;
            --nav-height: 3.75rem;
        }
        * { box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body {
            margin: 0;
            color: var(--text);
            background: var(--paper);
            font-family: "Didact Gothic", "Gill Sans", sans-serif;
            font-size: 20px;
            line-height: 1.45;
        }
        a { color: var(--burgundy); }
        .site-nav {
            position: sticky;
            top: 0;
            z-index: 10;
            display: flex;
            justify-content: flex-end;
            align-items: center;
            height: var(--nav-height);
            padding: 0 1.5rem;
            background: #fff;
            box-shadow: 4px 4px 8px 2px rgba(0,0,0,0.18);
        }
        .site-nav a {
            color: var(--burgundy);
            text-decoration: none;
        }
        .site-nav ul {
            display: flex;
            gap: 1.4rem;
            margin: 0;
            padding: 0;
            list-style: none;
        }
        .cover {
            min-height: calc(100vh - var(--nav-height));
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 3rem 1.5rem 4rem;
            text-align: center;
        }
        .cover h1 {
            margin: 0 0 0.6rem;
            max-width: 100%;
            font-size: clamp(1.8rem, 6vw, 3.6rem);
            font-weight: normal;
            letter-spacing: 0.06em;
        }
        .cover p {
            max-width: 40rem;
            margin: 0 0 2rem;
            padding: 0 0.5rem;
            color: var(--muted);
            font-size: 1.2rem;
        }
        .cover .logo {
            width: min(28rem, 70vw);
            height: auto;
            color: var(--burgundy);
        }
        .cover .logo [stroke="rgb(0%, 0%, 0%)"],
        .cover .logo [stroke="#000000"] {
            stroke: currentColor;
        }
        .cover .logo [fill="rgb(0%, 0%, 0%)"],
        .cover .logo [fill="#000000"] {
            fill: currentColor;
        }
        main { padding: 0 1.5rem 3rem; }
        section {
            max-width: min(72rem, 100%);
            margin: 0 auto;
            padding: 3.5rem 0 1rem;
            scroll-margin-top: var(--nav-height);
        }
        section h2 {
            margin: 0 0 1.2rem;
            color: var(--burgundy);
            font-size: 2rem;
            font-weight: normal;
            letter-spacing: 0.04em;
        }
        section h3 {
            margin: 1.6rem 0 0.5rem;
            color: var(--burgundy);
            font-size: 1.2rem;
        }
        .table-wrap {
            max-width: 100%;
            overflow-x: auto;
        }
        .catalogue-tools {
            margin: 0 0 1.2rem;
        }
        .catalogue-toolbar {
            margin-top: 0.7rem;
            padding: 1rem 1.1rem 0.95rem;
            background: #faf6f7;
            border: 1px solid var(--line);
        }
        .catalogue-toolbar[hidden] {
            display: none;
        }
        .catalogue-search {
            margin-bottom: 0.95rem;
        }
        .catalogue-filters-toggle {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 2.2rem;
            height: 2.2rem;
            padding: 0;
            border: 1px solid #800032;
            border-radius: 999px;
            background: #fff;
            color: var(--burgundy);
            cursor: pointer;
        }
        .catalogue-filters-toggle[aria-expanded="true"],
        .catalogue-filters-toggle.is-active {
            background: #800032;
            color: #fff;
        }
        .catalogue-filters-toggle svg {
            width: 1.05rem;
            height: 1.05rem;
            fill: none;
            stroke: currentColor;
            stroke-width: 2;
            stroke-linecap: round;
        }
        .catalogue-search input {
            width: min(28rem, 100%);
            padding: 0.45rem 0.7rem;
            border: 1px solid #800032;
            background: #fff;
            color: var(--text);
            font: inherit;
            font-weight: normal;
        }
        .catalogue-search input:focus,
        .catalogue-filters-toggle:focus,
        .catalogue-chip:focus,
        #catalogue-reset:focus {
            outline: none;
            box-shadow: 0 0 2px 2px rgba(128, 0, 50, 0.8);
        }
        .catalogue-facets {
            display: flex;
            flex-direction: column;
            gap: 0.7rem;
        }
        .catalogue-facet {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.45rem 0.7rem;
        }
        .catalogue-facet-label {
            min-width: 5.5rem;
            color: var(--burgundy);
            font-weight: bold;
        }
        .catalogue-chips {
            display: flex;
            flex-wrap: wrap;
            gap: 0.4rem;
        }
        .catalogue-chip {
            margin: 0;
            padding: 0.12rem 0.7rem;
            border: 1px solid #800032;
            border-radius: 999px;
            background: #fff;
            color: var(--burgundy);
            font: inherit;
            font-size: 0.9rem;
            cursor: pointer;
        }
        .catalogue-chip[aria-pressed="true"] {
            background: #800032;
            color: #fff;
        }
        .catalogue-status {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.6rem 1rem;
            margin-top: 0.95rem;
        }
        .catalogue-status p {
            margin: 0;
            color: var(--muted);
        }
        #catalogue-reset {
            margin-left: auto;
            padding: 0;
            border: 0;
            background: none;
            color: var(--burgundy);
            font: inherit;
            text-decoration: underline;
            cursor: pointer;
        }
        #catalogue-reset:disabled {
            color: var(--muted);
            text-decoration: none;
            cursor: default;
        }
        table {
            width: 100%;
            min-width: 56rem;
            border-collapse: collapse;
            background: #fff;
        }
        th, td {
            padding: 0.55rem 0.6rem;
            border-bottom: 1px solid var(--line);
            text-align: left;
            vertical-align: top;
        }
        thead th {
            vertical-align: middle;
            border-bottom: 2px solid var(--burgundy);
        }
        tbody tr:nth-child(even) { background: #faf6f7; }
        #catalogue a { text-decoration: none; }
        .catalogue-preview-trigger {
            display: block;
            margin: 0;
            padding: 0;
            border: 1px solid var(--line);
            background: #fff;
            cursor: pointer;
        }
        .catalogue-preview-trigger img {
            display: block;
            width: 3.4rem;
            height: auto;
        }
        .catalogue-preview-trigger:focus {
            outline: none;
            box-shadow: 0 0 2px 2px rgba(128, 0, 50, 0.8);
        }
        #catalogue-preview-panel {
            position: fixed;
            z-index: 20;
            padding: 0.35rem;
            background: #fff;
            border: 1px solid var(--line);
            box-shadow: 4px 4px 8px 2px rgba(0,0,0,0.18);
            pointer-events: none;
        }
        #catalogue-preview-panel[hidden] {
            display: none;
        }
        #catalogue-preview-panel img {
            display: block;
            max-width: min(28rem, calc(100vw - 2rem));
            max-height: calc(100vh - 2rem);
        }
        .catalogue-sort,
        .catalogue-label {
            display: block;
            width: 100%;
            margin: 0;
            padding: 0;
            border: 0;
            background: none;
            color: var(--burgundy);
            font: inherit;
            font-weight: bold;
            text-align: left;
        }
        .catalogue-sort {
            cursor: pointer;
        }
        @media (max-width: 720px) {
            .site-nav ul { flex-wrap: wrap; gap: 0.8rem 1.2rem; }
            .cover { padding-top: 2rem; }
            .catalogue-facet-label { min-width: 100%; }
            #catalogue-reset { margin-left: 0; }
        }
"""


CATALOGUE_SCRIPT = """
        (function () {
            var table = document.getElementById("catalogue");
            if (!table || !table.tHead || !table.tBodies.length) {
                return;
            }

            var tbody = table.tBodies[0];
            var sortButtons = table.tHead.querySelectorAll("[data-sort]");
            var search = document.getElementById("catalogue-search");
            var filtersToggle = document.getElementById("catalogue-filters-toggle");
            var filtersPanel = document.getElementById("catalogue-filters");
            var facets = document.querySelectorAll(".catalogue-facet");
            var countLabel = document.getElementById("catalogue-count");
            var resetButton = document.getElementById("catalogue-reset");
            var sortColumn = 0;
            var sortDirection = 1;
            var numericColumns = { 0: true, 4: true };

            function cellText(row, index) {
                return (row.cells[index].textContent || "").replace(/\\s+/g, " ").trim();
            }

            function compareValues(left, right, column) {
                if (left === "" && right === "") {
                    return 0;
                }
                if (left === "") {
                    return 1;
                }
                if (right === "") {
                    return -1;
                }
                if (numericColumns[column]) {
                    return Number(left) - Number(right);
                }
                return left.localeCompare(right, "de", { sensitivity: "base" });
            }

            function selectedChips(facet) {
                return Array.prototype.map.call(
                    facet.querySelectorAll('.catalogue-chip[aria-pressed="true"]'),
                    function (chip) {
                        return chip.getAttribute("data-value");
                    }
                );
            }

            function multiMatches(actual, selected) {
                var actualLower = actual.toLocaleLowerCase("de");
                for (var i = 0; i < selected.length; i += 1) {
                    var wanted = selected[i];
                    if (wanted === "__empty__") {
                        if (actual === "") {
                            return true;
                        }
                    } else if (actualLower === wanted.toLocaleLowerCase("de")) {
                        return true;
                    }
                }
                return false;
            }

            function rowMatches(row) {
                var query = ((search && search.value) || "").trim().toLocaleLowerCase("de");
                if (query) {
                    var composer = cellText(row, 1).toLocaleLowerCase("de");
                    var title = cellText(row, 2).toLocaleLowerCase("de");
                    if (composer.indexOf(query) === -1 && title.indexOf(query) === -1) {
                        return false;
                    }
                }
                for (var i = 0; i < facets.length; i += 1) {
                    var facet = facets[i];
                    var selected = selectedChips(facet);
                    var column = Number(facet.getAttribute("data-column"));
                    if (selected.length && !multiMatches(cellText(row, column), selected)) {
                        return false;
                    }
                }
                return true;
            }

            function updateStatus(visibleCount) {
                countLabel.textContent = visibleCount === 1 ? "1 Stück" : visibleCount + " Stücke";
                resetButton.disabled = !hasActiveFilters();
            }

            function hasActiveFilters() {
                if (search && (search.value || "").trim()) {
                    return true;
                }
                return Boolean(document.querySelector('.catalogue-chip[aria-pressed="true"]'));
            }

            function setFiltersOpen(open) {
                if (!filtersPanel || !filtersToggle) {
                    return;
                }
                filtersPanel.hidden = !open;
                filtersToggle.setAttribute("aria-expanded", open ? "true" : "false");
                filtersToggle.setAttribute(
                    "aria-label",
                    open ? "Suche und Filter schließen" : "Suche und Filter öffnen"
                );
                if (open && search) {
                    search.focus();
                }
            }

            function syncFiltersToggle() {
                if (!filtersToggle) {
                    return;
                }
                filtersToggle.classList.toggle("is-active", hasActiveFilters());
            }

            function clearFilters() {
                if (search) {
                    search.value = "";
                }
                var chips = document.querySelectorAll(".catalogue-chip");
                for (var i = 0; i < chips.length; i += 1) {
                    chips[i].setAttribute("aria-pressed", "false");
                }
                syncFiltersToggle();
            }

            function updateSortIndicators() {
                for (var i = 0; i < sortButtons.length; i += 1) {
                    var button = sortButtons[i];
                    var column = Number(button.getAttribute("data-sort"));
                    var label = button.getAttribute("data-label");
                    var marker = "";
                    if (column === sortColumn) {
                        marker = sortDirection === 1 ? " ▲" : " ▼";
                        button.setAttribute("aria-sort", sortDirection === 1 ? "ascending" : "descending");
                    } else {
                        button.removeAttribute("aria-sort");
                    }
                    button.textContent = label + marker;
                }
            }

            function apply() {
                var rows = Array.prototype.slice.call(tbody.rows);
                rows.sort(function (left, right) {
                    var compared = compareValues(
                        cellText(left, sortColumn),
                        cellText(right, sortColumn),
                        sortColumn
                    );
                    if (compared === 0) {
                        compared = Number(cellText(left, 0)) - Number(cellText(right, 0));
                    }
                    if (cellText(left, sortColumn) === "" || cellText(right, sortColumn) === "") {
                        return compared;
                    }
                    return sortDirection * compared;
                });
                var visibleCount = 0;
                for (var i = 0; i < rows.length; i += 1) {
                    var visible = rowMatches(rows[i]);
                    rows[i].hidden = !visible;
                    if (visible) {
                        visibleCount += 1;
                    }
                    tbody.appendChild(rows[i]);
                }
                updateSortIndicators();
                updateStatus(visibleCount);
                syncFiltersToggle();
            }

            for (var i = 0; i < sortButtons.length; i += 1) {
                sortButtons[i].addEventListener("click", function (event) {
                    var column = Number(event.currentTarget.getAttribute("data-sort"));
                    if (column === sortColumn) {
                        sortDirection = -sortDirection;
                    } else {
                        sortColumn = column;
                        sortDirection = 1;
                    }
                    apply();
                });
            }

            if (filtersToggle) {
                filtersToggle.addEventListener("click", function () {
                    setFiltersOpen(filtersPanel.hidden);
                });
            }

            if (filtersPanel) {
                filtersPanel.addEventListener("keydown", function (event) {
                    if (event.key === "Escape") {
                        setFiltersOpen(false);
                        filtersToggle.focus();
                    }
                });
            }

            if (search) {
                search.addEventListener("input", apply);
            }

            for (var j = 0; j < facets.length; j += 1) {
                facets[j].addEventListener("click", function (event) {
                    var chip = event.target.closest(".catalogue-chip");
                    if (!chip) {
                        return;
                    }
                    var pressed = chip.getAttribute("aria-pressed") === "true";
                    chip.setAttribute("aria-pressed", pressed ? "false" : "true");
                    apply();
                });
            }

            if (resetButton) {
                resetButton.addEventListener("click", function () {
                    clearFilters();
                    apply();
                });
            }

            apply();
        })();

        (function () {
            var panel = document.getElementById("catalogue-preview-panel");
            var panelImage = panel ? panel.querySelector("img") : null;
            var triggers = document.querySelectorAll(".catalogue-preview-trigger");
            var openTrigger = null;
            var pinned = false;

            if (!panel || !panelImage || !triggers.length) {
                return;
            }

            function placePanel(trigger) {
                var rect = trigger.getBoundingClientRect();
                var width = panel.offsetWidth;
                var height = panel.offsetHeight;
                var left = rect.right + 10;
                var top = rect.top;
                if (left + width > window.innerWidth - 8) {
                    left = rect.left - width - 10;
                }
                if (left < 8) {
                    left = 8;
                }
                if (top + height > window.innerHeight - 8) {
                    top = window.innerHeight - height - 8;
                }
                if (top < 8) {
                    top = 8;
                }
                panel.style.left = left + "px";
                panel.style.top = top + "px";
            }

            function showPreview(trigger, pin) {
                var source = trigger.getAttribute("data-preview");
                if (!source) {
                    return;
                }
                openTrigger = trigger;
                pinned = Boolean(pin);
                panelImage.onload = function () {
                    if (openTrigger === trigger) {
                        placePanel(trigger);
                    }
                };
                panelImage.src = source;
                panelImage.alt = trigger.getAttribute("aria-label") || "Vorschau";
                panel.hidden = false;
                placePanel(trigger);
            }

            function hidePreview() {
                openTrigger = null;
                pinned = false;
                panel.hidden = true;
                panelImage.removeAttribute("src");
            }

            for (var i = 0; i < triggers.length; i += 1) {
                triggers[i].addEventListener("mouseenter", function (event) {
                    if (!pinned) {
                        showPreview(event.currentTarget, false);
                    }
                });
                triggers[i].addEventListener("mouseleave", function () {
                    if (!pinned) {
                        hidePreview();
                    }
                });
                triggers[i].addEventListener("focus", function (event) {
                    showPreview(event.currentTarget, false);
                });
                triggers[i].addEventListener("blur", function () {
                    if (!pinned) {
                        hidePreview();
                    }
                });
                triggers[i].addEventListener("click", function (event) {
                    event.preventDefault();
                    if (pinned && openTrigger === event.currentTarget) {
                        hidePreview();
                    } else {
                        showPreview(event.currentTarget, true);
                    }
                });
            }

            document.addEventListener("click", function (event) {
                if (!pinned) {
                    return;
                }
                if (event.target.closest(".catalogue-preview-trigger")) {
                    return;
                }
                hidePreview();
            });
            document.addEventListener("keydown", function (event) {
                if (event.key === "Escape") {
                    hidePreview();
                }
            });
            window.addEventListener("scroll", function () {
                if (openTrigger && !panel.hidden) {
                    placePanel(openTrigger);
                }
            }, true);
            window.addEventListener("resize", function () {
                if (openTrigger && !panel.hidden) {
                    placePanel(openTrigger);
                }
            });
        })();
"""


def unique_column_values(pieces: list[Piece], attribute: str) -> list[str]:
    values = {getattr(piece, attribute) for piece in pieces if getattr(piece, attribute)}
    if attribute == "voices":
        return sorted(values, key=lambda value: int(value))
    return sorted(values, key=lambda value: value.casefold())


def chip_group(pieces: list[Piece], column: int, attribute: str, label: str) -> str:
    chips = []
    for value in unique_column_values(pieces, attribute):
        chips.append(
            f'<button type="button" class="catalogue-chip" data-value="{escape_attr(value)}" '
            f'aria-pressed="false">{escape_text(value)}</button>'
        )
    if any(not getattr(piece, attribute) for piece in pieces):
        chips.append(
            '<button type="button" class="catalogue-chip" data-value="__empty__" '
            'aria-pressed="false">—</button>'
        )
    return (
        f'<div class="catalogue-facet" data-column="{column}">'
        f'<span class="catalogue-facet-label">{escape_text(label)}</span>'
        f'<div class="catalogue-chips">{"".join(chips)}</div>'
        "</div>"
    )


def catalogue_toolbar(pieces: list[Piece]) -> str:
    return "\n".join(
        [
            '                <div class="catalogue-tools">',
            '                    <button type="button" class="catalogue-filters-toggle" '
            'id="catalogue-filters-toggle" aria-expanded="false" '
            'aria-controls="catalogue-filters" aria-label="Suche und Filter öffnen">',
            '                        <svg viewBox="0 0 24 24" aria-hidden="true">',
            '                            <circle cx="11" cy="11" r="6.5"></circle>',
            '                            <path d="M16 16.5 L21 21.5"></path>',
            "                        </svg>",
            "                    </button>",
            '                    <div class="catalogue-toolbar" id="catalogue-filters" hidden>',
            '                        <div class="catalogue-search">',
            '                            <input id="catalogue-search" type="search" '
            'placeholder="Komponist oder Titel" autocomplete="off">',
            "                        </div>",
            '                        <div class="catalogue-facets">',
            f"                            {chip_group(pieces, 3, 'language', 'Sprache')}",
            f"                            {chip_group(pieces, 4, 'voices', 'Stimmen')}",
            f"                            {chip_group(pieces, 5, 'epoque', 'Epoche')}",
            "                        </div>",
            '                        <div class="catalogue-status">',
            '                            <p id="catalogue-count"></p>',
            '                            <button type="button" id="catalogue-reset">Zurücksetzen</button>',
            "                        </div>",
            "                    </div>",
            "                </div>",
        ]
    )


def catalogue_header() -> str:
    columns = [
        ("Nummer", False),
        ("Komponist", True),
        ("Titel", True),
        ("Sprache", True),
        ("Stimmen", True),
        ("Epoche", True),
        ("Vorschau", False),
        ("Noten", False),
        ("MIDIs", False),
    ]
    cells = []
    for index, (label, sortable) in enumerate(columns):
        if sortable:
            heading = (
                f'<button type="button" class="catalogue-sort" data-sort="{index}" '
                f'data-label="{escape_attr(label)}">{escape_text(label)}</button>'
            )
        else:
            heading = f'<span class="catalogue-label">{escape_text(label)}</span>'
        cells.append(f"                            <th>{heading}</th>")
    return "\n".join(cells)


def published_href(piece: Piece, filename: str) -> str:
    return escape_text(f"{piece.folder}/{filename}")


def published_preview_href(piece: Piece) -> str:
    return escape_text(f"{piece.folder}/preview.png")


def local_preview_href(piece: Piece) -> str:
    return escape_text(f"previews/{piece.number}.png")


def website_logo_markup() -> str:
    path = repo_root() / "tools" / "logo.svg"
    if not path.is_file():
        raise SystemExit(f"Website logo is missing: {path}")
    text = path.read_text(encoding="utf-8").strip()
    if not text.startswith("<svg"):
        raise SystemExit(f"Website logo is not an SVG: {path}")
    text = re.sub(r'\s(?:width|height)="[^"]*"', "", text, count=2)
    return text.replace(
        "<svg ",
        '<svg class="logo" role="img" aria-label="Logo von Nun singet und seid froh" ',
        1,
    )


def local_href(piece: Piece, filename: str, index_dir: Path) -> str:
    target = (piece.directory / filename).resolve()
    relative = Path(os.path.relpath(target, index_dir.resolve()))
    return escape_text(relative.as_posix())


def pdf_link(href: str, label: str) -> str:
    return f'<a href="{href}" target="_blank" rel="noopener noreferrer">{label}</a>'


def notes_cell(piece: Piece, href) -> str:
    if piece.commentary:
        return (
            "\n".join(
                [
                    f'                                {pdf_link(href(piece, piece.stem + "-sheet.pdf"), "Noten")}<br/>',
                    f'                                {pdf_link(href(piece, piece.stem + "-commentary.pdf"), "Kommentar")}<br/>',
                    f'                                {pdf_link(href(piece, piece.stem + ".pdf"), "Noten + Kommentar")}',
                ]
            )
        )
    return pdf_link(href(piece, piece.stem + ".pdf"), "PDF")


def preview_cell(piece: Piece, preview_href, preview_numbers: set[int]) -> str:
    if piece.number not in preview_numbers:
        return "                            <td></td>"
    source = preview_href(piece)
    label = escape_attr(f"Vorschau: {piece.title}")
    return (
        "                            <td>"
        f'<button type="button" class="catalogue-preview-trigger" '
        f'data-preview="{source}" aria-label="{label}">'
        f'<img src="{source}" alt="" loading="lazy">'
        "</button></td>"
    )


def render_index(
    pieces: list[Piece],
    href=published_href,
    preview_href=published_preview_href,
    preview_numbers: set[int] | None = None,
) -> str:
    if preview_numbers is None:
        preview_numbers = {piece.number for piece in pieces}
    rows = []
    for piece in pieces:
        notes = notes_cell(piece, href)
        if piece.commentary:
            notes_html = f"                            <td>\n{notes}\n                            </td>"
        else:
            notes_html = f"                            <td>{notes}</td>"
        rows.append(
            "\n".join(
                [
                    "                        <tr>",
                    f"                            <td>{piece.number}</td>",
                    f"                            <td>{escape_text(piece.composer)}</td>",
                    f"                            <td>{escape_text(piece.title)}</td>",
                    f"                            <td>{escape_text(piece.language)}</td>",
                    f"                            <td>{escape_text(piece.voices)}</td>",
                    f"                            <td>{escape_text(piece.epoque)}</td>",
                    preview_cell(piece, preview_href, preview_numbers),
                    notes_html,
                    f'                            <td><a href="{href(piece, piece.stem + ".zip")}">ZIP</a></td>',
                    "                        </tr>",
                ]
            )
        )

    body = "\n".join(rows)
    header = catalogue_header()
    toolbar = catalogue_toolbar(pieces)
    logo = website_logo_markup()
    return f"""<!DOCTYPE html>
<html lang="de">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Nun singet und seid froh</title>
        <link href="https://fonts.googleapis.com/css?family=Didact+Gothic" rel="stylesheet">
        <style>{PAGE_STYLE}        </style>
    </head>
    <body>
        <header class="cover" id="cover">
            <h1>Nun singet und seid froh</h1>
            <p><em>Eine freie Edition von Advents- und Weihnachtsliedern für Chor a capella.</em></p>
            <p></p>
            <p></p>
            <p></p>
            {logo}
        </header>
        <nav class="site-nav">
            <ul>
                <li><a href="#katalog">Katalog</a></li>
                <li><a href="#mitmachen">Mitmachen</a></li>
            </ul>
        </nav>
        <main>
            <section id="katalog">
                <h2>Katalog</h2>
{toolbar}
                <div class="table-wrap">
                    <table id="catalogue">
                        <thead>
                            <tr>
{header}
                            </tr>
                        </thead>
                        <tbody>
{body}
                        </tbody>
                    </table>
                </div>
            </section>
            <section id="mitmachen">
                <h2>Mitmachen</h2>
                <p>Die redaktionelle Arbeit wird auf <a
                href="https://github.com/nun-singet-und-seid-froh/nun-singet-und-seid-froh">GitHub</a>
                koordiniert.</p> <p>Wenn Du Dich beteiligen willst, lies <a
                href="https://github.com/nun-singet-und-seid-froh/nun-singet-und-seid-froh/wiki/how-to-add-a-new-piece">wie
                man ein neues Stück hinzufügt</a> oder <a
                href="https://github.com/nun-singet-und-seid-froh/nun-singet-und-seid-froh/wiki/how-to-proofread-a-piece">wie
                man ein Stück Korrektur liest</a>.</p>
                <p>Fragen und Hinweise, insbesondere zu Errata, nehmen wir gern
                unter <a
                href="mailto:info@nun-singet-und-seid-froh.info">info@nun-singet-und-seid-froh.info</a>
                entgegen.</p> </section>
        </main>
        <div id="catalogue-preview-panel" hidden>
            <img alt="">
        </div>
        <script>{CATALOGUE_SCRIPT}        </script>
    </body>
</html>
"""


def write_index(
    pieces: list[Piece],
    output_dir: Path,
    href=published_href,
    preview_href=published_preview_href,
    preview_numbers: set[int] | None = None,
) -> None:
    index_path = output_dir / "index.html"
    index_path.write_text(
        render_index(
            pieces,
            href=href,
            preview_href=preview_href,
            preview_numbers=preview_numbers,
        ),
        encoding="utf-8",
    )
    index_path.chmod(0o644)


def warn_missing_local_files(pieces: list[Piece]) -> None:
    for piece in pieces:
        missing = [
            name
            for name in expected_files(piece)
            if not (piece.directory / name).is_file()
        ]
        if missing:
            print(
                f"Missing local files for {piece.stem}: {', '.join(missing)}",
                file=sys.stderr,
                flush=True,
            )


def build_local_index(output_dir: Path) -> None:
    pieces = discover_pieces(repo_root() / "scores")
    output_dir.mkdir(parents=True, exist_ok=True)
    warn_missing_local_files(pieces)
    preview_dir = output_dir / "previews"
    preview_dir.mkdir(parents=True, exist_ok=True)
    preview_numbers: set[int] = set()
    for piece in pieces:
        destination = preview_dir / f"{piece.number}.png"
        if render_piece_preview(piece, destination, strict=False):
            preview_numbers.add(piece.number)
    write_index(
        pieces,
        output_dir,
        href=lambda piece, filename: local_href(piece, filename, output_dir),
        preview_href=local_preview_href,
        preview_numbers=preview_numbers,
    )
    print(f"Wrote local catalogue {output_dir / 'index.html'}", flush=True)


def write_manifest(plan: DeployPlan, manifest_path: Path) -> None:
    payload = {
        "mode": plan.mode,
        "skip": plan.skip,
        "reason": plan.reason,
        "upload_index": not plan.skip,
        "upload_folders": plan.upload_folders,
        "delete_folders": plan.delete_folders,
    }
    manifest_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2), flush=True)


def build_site(
    output_dir: Path,
    skip_compile: bool,
    changed_from: str | None,
    manifest_path: Path,
    plan_only: bool,
) -> None:
    root = repo_root()
    pieces = discover_pieces(root / "scores")
    plan = plan_deployment(pieces, changed_from)
    print(f"Deploy plan: {plan.mode}; {plan.reason}", flush=True)

    if plan_only:
        write_manifest(plan, manifest_path)
        return

    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)
    output_dir.chmod(0o755)

    if plan.pieces and not skip_compile:
        require_docker()

    for piece in plan.pieces:
        if not skip_compile:
            compile_piece(piece)
        stage_piece(piece, output_dir)

    write_index(pieces, output_dir)
    write_manifest(plan, manifest_path)
    print(
        f"Staged {len(plan.pieces)} published pieces in {output_dir}",
        flush=True,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        help="Directory that receives the staged website (default: site), or the local catalogue (default: build)",
    )
    parser.add_argument(
        "--skip-compile",
        action="store_true",
        help="Stage already compiled files without running make",
    )
    parser.add_argument(
        "--changed-from",
        help="Build only pieces changed since this commit",
    )
    parser.add_argument(
        "--manifest",
        default="deploy-manifest.json",
        help="Path for the deploy manifest (default: deploy-manifest.json)",
    )
    parser.add_argument(
        "--plan-only",
        action="store_true",
        help="Write the deploy manifest without compiling or staging",
    )
    parser.add_argument(
        "--local",
        action="store_true",
        help="Write index.html with links to compiled files in the score directories",
    )
    args = parser.parse_args()

    os.chdir(repo_root())
    if args.local:
        output_dir = Path(args.output) if args.output else repo_root() / "build"
        if not output_dir.is_absolute():
            output_dir = Path.cwd() / output_dir
        build_local_index(output_dir)
        return 0

    output_dir = Path(args.output or "site")
    if not output_dir.is_absolute():
        output_dir = Path.cwd() / output_dir
    manifest_path = Path(args.manifest)
    if not manifest_path.is_absolute():
        manifest_path = Path.cwd() / manifest_path

    build_site(
        output_dir,
        skip_compile=args.skip_compile,
        changed_from=args.changed_from,
        manifest_path=manifest_path,
        plan_only=args.plan_only,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
