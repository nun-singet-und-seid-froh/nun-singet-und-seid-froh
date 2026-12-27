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
COMMENTARY_REBUILD_FILES = {
    "tools/ilf2iltex.py",
    "tools/template_begin.tex",
    "tools/template_end.tex",
}


@dataclass(frozen=True)
class Piece:
    number: int
    directory: Path
    stem: str
    title: str
    composer: str
    commentary: bool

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
    skip = not upload_folders and not delete_folders
    if skip:
        reason = "no published piece or catalogue files changed"
    elif selected:
        reason = "published pieces changed"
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
    target.chmod(0o755)


def escape_text(value: str) -> str:
    return html.escape(value, quote=False)


def published_href(piece: Piece, filename: str) -> str:
    return escape_text(f"{piece.folder}/{filename}")


def local_href(piece: Piece, filename: str, index_dir: Path) -> str:
    target = (piece.directory / filename).resolve()
    relative = Path(os.path.relpath(target, index_dir.resolve()))
    return escape_text(relative.as_posix())


def notes_cell(piece: Piece, href) -> str:
    if piece.commentary:
        return (
            "\n".join(
                [
                    f'                                <a href="{href(piece, piece.stem + "-sheet.pdf")}">Noten</a><br/>',
                    f'                                <a href="{href(piece, piece.stem + "-commentary.pdf")}">Kommentar</a><br/>',
                    f'                                <a href="{href(piece, piece.stem + ".pdf")}">Noten + Kommentar</a>',
                ]
            )
        )
    return f'<a href="{href(piece, piece.stem + ".pdf")}">PDF</a>'


def render_index(pieces: list[Piece], href=published_href) -> str:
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
                    notes_html,
                    f'                            <td><a href="{href(piece, piece.stem + ".zip")}">ZIP</a></td>',
                    "                        </tr>",
                ]
            )
        )

    body = "\n".join(rows)
    return f"""<!DOCTYPE html>
<html lang="de">
    <head>
        <title>Nun singet und seid froh</title>
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/purecss@3.0.0/build/pure-min.css" integrity="sha384-X38yfunGUhNzHpBaEBsWLO+A0HDYOQi8ufWDkZ0k9e0eXz/tH3II7uKZ9msv++Ls" crossorigin="anonymous">
    </head>
    <body style="padding: 0 2em;">
        <div class="pure-g">
            <header class="pure-u-24-24">
                <h1>Nun singet und seid froh!</h1>
                <p>Nun singet und seid froh ist eine freie Edition von Weihnachtsliedern für Chor a capella.</p>
            </header>
            <div class="pure-u-24-24">
                <table class="pure-table pure-table-horizontal">
                    <thead>
                        <tr>
                            <td>Nummer</td>
                            <td>Komponist</td>
                            <td>Titel</td>
                            <td>Noten</td>
                            <td>MIDIs</td>
                        </tr>
                    </thead>
                    <tbody>
{body}
                    </tbody>
                </table>
            </div>
            <div class="pure-u-24-24" style="padding-top: 2em;">
                <a href="mailto:info@nun-singet-und-seid-froh.info">Kontakt</a>
                <a href="https://github.com/nun-singet-und-seid-froh">Mitmachen</a>
            </div>
        </div>
    </body>
</html>
"""


def write_index(pieces: list[Piece], output_dir: Path, href=published_href) -> None:
    index_path = output_dir / "index.html"
    index_path.write_text(render_index(pieces, href=href), encoding="utf-8")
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
    write_index(
        pieces,
        output_dir,
        href=lambda piece, filename: local_href(piece, filename, output_dir),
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
