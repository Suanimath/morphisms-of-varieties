"""Select the public project, validate the release archives and build a file list."""
import hashlib
from io import BytesIO
from pathlib import Path, PurePosixPath
import re
import stat
from zipfile import BadZipFile, ZipFile
import zlib


class Failure(RuntimeError):
    """A release error safe to print without reproducing file contents."""


def require(condition, message):
    if not condition:
        raise Failure(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


FILE_LIMIT = 100 * 1024**2
SITE_LIMIT = 1_000_000_000
PREFIX = "project/"
MANIFEST = PREFIX + "FILES.sha256"
ORIGINALS = {"revised-manuscript.pdf", "FQ-automorphisms-Main.pdf"}
ORIGINAL_NAME = re.compile(rb"(?:revised-manuscript|FQ-automorphisms-Main)\.pdf", re.I)
FULL = "Morphisms-of-Varieties-Sources"
GENERAL = "General-Theory-Sources"
TEXTBOOK = "Morphisms-of-Varieties-Textbook"
WEB = "Morphisms-of-Varieties-Web"
ARCHIVES = {name + ".zip" for name in (FULL, GENERAL, TEXTBOOK, WEB)}
OTHER_BOOKS = {
    "pdf/General-Theory.pdf": "Pullback Fibres of Morphisms of Varieties",
    "pdf/Morphisms-Contents.pdf": "Morphisms of Varieties",
    "pdf/Research-Guide.pdf": "态射的上同调重构",
}
BOOKS = set(OTHER_BOOKS) | {"pdf/Morphisms-of-Varieties.pdf", "pdf/Pullback-Fibres.pdf"}
OUTPUTS = BOOKS | ARCHIVES | {"研究导读.md", "SHA256SUMS"}
LEGACY = {"monograph/Morphisms.pdf", "monograph/sources.zip"}
ROOTS = {"monograph", "research", "theory", "tools", "web"}
ESSENTIAL = {
    "README.md", "monograph/graduate/Morphisms-of-Varieties.tex", "monograph/guide/Research-Guide.tex",
    "theory/Pullback-Fibres.tex", "theory/General-Theory.tex", "research/README.md",
    "tools/edition.py", "tools/pages.py", "tools/project_files.py", "tools/test_pages.py",
    "tools/pages.md", "web/build.py", "web/tags.json",
}
OPTIONAL_ROOT_DOCS = {"proof-audit.md", "PROOF-AUDIT.md", "LICENSE", "LICENSE.md"}
DRAFT = "theory/general/schoen.tex"
SKIP_DIRS = {".git", "__pycache__", ".venv", ".pytest_cache", ".mypy_cache", "node_modules"}
SKIP_SUFFIXES = {".pyc", ".pyo", ".tmp", ".aux", ".log", ".out", ".toc", ".fls", ".synctex"}
UNSAFE = re.compile(
    r"(?:^|[/_.-])(?:secret|password|credentials?|private|oauth|token|keyring|"
    r"backup|tmp|config|debug|chat|conversation|transcript|history)(?=$|[/_.-])", re.I)
COMPONENT = re.compile(r"[A-Za-z0-9_\u3400-\u9fff][A-Za-z0-9_.\u3400-\u9fff-]*")
ASSET = re.compile(
    r"web/assets/(?:mark\.svg|reader\.(?:css|js)|math/(?:LICENSE|info\.json|katex\.min\.(?:css|js))|"
    r"math/fonts/KaTeX_[A-Za-z0-9_-]+\.woff2|"
    r"fonts/source-(?:serif-4|sans-3)(?:\.LICENSE\.txt|\.json|-[A-Za-z0-9_-]+\.woff2))")


def safe_path(name):
    return (not UNSAFE.search(name) and
            all(COMPONENT.fullmatch(part) for part in name.split("/")))


def source_name(name, drafts):
    if not safe_path(name):
        return False
    if name in OPTIONAL_ROOT_DOCS or name == "README.md":
        return True
    if not drafts and (name.startswith("theory/notes/") or name == DRAFT):
        return False
    if name.startswith("web/assets/"):
        return bool(ASSET.fullmatch(name))
    if name in {"theory/checks/mixed/four_groups.g", "theory/checks/mixed/hurwitz.g",
                "theory/notes/handover-mixed-four-final.g", "theory/notes/handover-mixed-hurwitz.g"}:
        return True
    if name in {"web/tags.json", "web/scripts/math.cjs"}:
        return True
    return (name.partition("/")[0] in ROOTS and
            PurePosixPath(name).suffix in {".py", ".tex", ".md", ".txt"})


def managed_path(name):
    """Recognize entries of earlier managed releases, including the optional supplement."""
    if not name.startswith(PREFIX):
        return False
    local = name.removeprefix(PREFIX)
    return (name == MANIFEST or local in ORIGINALS | LEGACY or source_name(local, True)
            or (local.startswith("output/") and local[7:] in OUTPUTS))


def selected(root, include_originals):
    """Traverse only project sources. Never descend into build caches or the repository metadata."""
    def walk(folder):
        require(folder.is_dir() and not folder.is_symlink(), "Missing or linked source directory")
        for path in sorted(folder.iterdir()):
            name = path.relative_to(root).as_posix()
            if path.name in SKIP_DIRS or path.name == ".DS_Store" or path.suffix in SKIP_SUFFIXES:
                continue
            if not include_originals and name in {"theory/notes", DRAFT}:
                continue
            require(not path.is_symlink(), "A source directory contains a symbolic link")
            require(safe_path(name), "A source directory contains an unsafe filename")
            if path.is_dir():
                yield from walk(path)
            else:
                require(source_name(name, include_originals) or name in LEGACY,
                        f"Unlisted project file {name}")
                yield name

    yield "README.md"
    yield from sorted(name for name in OPTIONAL_ROOT_DOCS if (root / name).is_file())
    for directory in sorted(ROOTS):
        yield from walk(root / directory)
    if include_originals:
        yield from sorted(ORIGINALS)
    for output in sorted(OUTPUTS):
        yield "output/" + output


def read_regular(root, name):
    path = root / name
    require(not any(p.is_symlink() for p in (path, *path.parents)) and path.is_file(),
            f"Missing or linked project file {name}")
    require(path.stat().st_size <= FILE_LIMIT, f"GitHub file size limit exceeded by {name}")
    data = path.read_bytes()
    require(len(data) <= FILE_LIMIT, f"Project file grew during inspection {name}")
    return data


def file_list(entries):
    """Format a reproducible sha256sum file relative to the published repository root."""
    return "".join(f"{entries[name][0]}  {name}\n"
                   for name in sorted(entries) if name != MANIFEST).encode("utf-8")


def checksums(data, label):
    result = {}
    for line in data.decode("utf-8").splitlines():
        sha, sep, name = line.partition("  ")
        require(re.fullmatch("[0-9a-f]{64}", sha) and sep and safe_path(name)
                and name not in result, f"Invalid or duplicate checksum in {label}")
        result[name] = sha
    return result


def archive_source(bundle, member):
    """Return the corresponding project path for a packaged text file."""
    if bundle == FULL:
        return member
    if bundle == GENERAL:
        return "tools/general-readme.md" if member == "README.md" else "theory/" + member
    if member == "README.md":
        return "tools/textbook-readme.md"
    if member == "tools/build.py":
        return "monograph/graduate/tools/standalone.py"
    return "monograph/graduate/" + member


def inspect_archive(name, data, site, files, general):
    """Read archives in memory. Do not extract or execute their contents."""
    bundle = Path(name).stem
    legacy = name == "monograph/sources.zip"
    prefix = "" if legacy else ("Morphisms-of-Varieties" if bundle == WEB else bundle) + "/"
    seen, recorded, total = set(), {}, 0
    stamp = None
    require(data.startswith(b"PK\x03\x04") and data[-22:-18] == b"PK\x05\x06",
            f"Unexpected data before or after the ZIP contents in {name}")
    try:
        with ZipFile(BytesIO(data)) as archive:
            require(not archive.comment and 0 < len(archive.infolist()) <= 100_000,
                    f"Unexpected archive metadata in {name}")
            for entry in archive.infolist():
                member = entry.filename.removeprefix(prefix)
                mode = stat.S_IFMT(entry.external_attr >> 16)
                require(entry.orig_filename == entry.filename == prefix + member
                        and member.casefold() not in seen
                        and not entry.is_dir() and mode in {0, stat.S_IFREG}
                        and not entry.flag_bits & 1 and not entry.comment
                        and (member == ".nojekyll" or safe_path(member)),
                        f"Unexpected path or member type inside {name}")
                seen.add(member.casefold())
                total += entry.file_size
                require(entry.file_size <= FILE_LIMIT and total <= SITE_LIMIT, f"Oversized ZIP in {name}")
                if bundle == WEB:
                    require(member in site and site[member][1] == entry.file_size,
                            f"The web ZIP differs from the audited website in {name}")
                elif legacy:
                    require(member in {"chapter01.tex", "Morphisms.tex", "outline.tex", "references.tex"},
                            "Unexpected file in the early sample archive")
                elif member != "SHA256SUMS":
                    local = archive_source(bundle, member)
                    require(source_name(local, False) and local in files
                            and PurePosixPath(member).suffix in {".tex", ".md", ".txt", ".py", ".g"},
                            f"Unlisted or draft source inside {name}")
                body = archive.read(entry)
                if member == "SHA256SUMS" and not legacy and bundle != WEB:
                    stamp = checksums(body, name)
                    continue
                sha = digest(body)
                recorded[member] = sha
                if legacy:
                    require(files.get("monograph/" + member) == (sha, len(body)),
                            f"Outdated chapter in {name}")
                elif bundle == WEB:
                    require(site[member][0] == sha, f"Rebuild {name} from the current website")
                elif bundle == GENERAL and member.endswith(".tex"):
                    # The general volume resolves edition switches before packaging.
                    require(general.get(local) == sha, f"Repack {name} after editing {local}")
                else:
                    require(files[local] == (sha, len(body)), f"Repack {name} after editing {local}")
    except (BadZipFile, NotImplementedError, RuntimeError, EOFError, zlib.error) as error:
        if isinstance(error, Failure):
            raise
        raise Failure(f"Cannot read the archive {name}") from None
    if legacy:
        require(len(recorded) == 4, "Missing chapter in the early sample archive")
    elif bundle == WEB:
        require(set(recorded) == set(site), "The web ZIP omits pages or assets")
    else:
        required = {FULL: "README.md", GENERAL: "General-Theory.tex",
                    TEXTBOOK: "Morphisms-of-Varieties.tex"}[bundle]
        require(required in recorded and recorded == stamp, f"Check package membership and hashes in {name}")


def assemble(root, site, stage, include_originals, public_text, inspect_pdf):
    """Append the project tree and return the full release fingerprints."""
    files, seen, archives, general = {}, set(), {}, {}
    total = sum(size for sha, size in site.values())
    for name in selected(root, include_originals):
        require(name.casefold() not in seen, f"Duplicate project path {name}")
        seen.add(name.casefold())
        data = read_regular(root, name)
        total += len(data)
        require(total <= SITE_LIMIT, "The site and project exceed the GitHub Pages size limit")
        fingerprint = digest(data), len(data)
        asset = name.removeprefix("web/")
        if name.startswith("web/assets/") and asset in site and asset != "assets/math/katex.min.css":
            require(site[asset] == fingerprint, f"Rebuild the reader after editing {name}")
        if name.endswith(".zip"):
            archives[name] = data
        elif name.endswith(".pdf"):
            output = name.removeprefix("output/")
            if output in site:
                require(site[output] == fingerprint, f"The public PDF changed during inspection {name}")
            else:
                inspect_pdf(data, name, title=OTHER_BOOKS.get(output), english=False,
                            allow_names=name in ORIGINALS)
        elif name.endswith(".woff2"):
            require(data.startswith(b"wOF2") and asset in site,
                    f"Rebuild the web fonts before releasing {name}")
        elif name == "output/SHA256SUMS":
            stamps = checksums(data, name)
        else:
            text = public_text(data, name, allow_names=name.endswith((".py", ".md", ".tex")))
            if name.startswith("theory/") and name.endswith(".tex"):
                # Match the edition builder's removal of passages specific to the full volume.
                normalized = text.replace("\r\n", "\n").replace("\r", "\n")
                edition = re.sub(r"\\ifdefined\\mainonly\b(.*?)\\else\b(.*?)\\fi\b",
                                 lambda m: r"\ifdefined\mainonly" + m[1] + r"\else\fi",
                                 normalized, flags=re.S)
                general[name] = digest(edition.encode("utf-8"))
        files[name] = fingerprint
        if stage is not None:
            target = stage / PREFIX / name
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as stream:
                stream.write(data)
    for name in sorted(ESSENTIAL):
        require(name in files, f"Missing required project source {name}")
    if include_originals:
        require(DRAFT in files and any(name.startswith("theory/notes/") for name in files),
                "Expected the original manuscripts and research drafts")
    required = OUTPUTS - {"SHA256SUMS", WEB + ".zip"}
    require(set(stamps) in (required, required | {WEB + ".zip"}),
            "The output checksums omit a book, guide or source archive")
    for name, sha in stamps.items():
        require(files["output/" + name][0] == sha, f"Stale checksum for output/{name}")
    for name, data in sorted(archives.items()):
        inspect_archive(name, data, site, files, general)
    entries = {**site, **{PREFIX + path: info for path, info in files.items()}}
    listing = file_list(entries)
    require(total + len(listing) <= SITE_LIMIT and len(listing) <= FILE_LIMIT, "Release list too large")
    entries[MANIFEST] = digest(listing), len(listing)
    if stage is not None:
        with (stage / MANIFEST).open("xb") as stream:
            stream.write(listing)
    print(f"Checked {len(files)} project files. The release has {len(entries)} files, "
          f"{(total + len(listing))/1e6:.1f} MB.\n{MANIFEST} SHA-256 {digest(listing)}", flush=True)
    return entries
