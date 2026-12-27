"""Audit and publish the Morphisms of Varieties website and source project.

The default is an offline audit. Only --publish can write to GitHub.
See pages.md for the publishing contract and troubleshooting instructions.
"""
import argparse
import gzip
import hashlib
from http.client import HTTPException
from html import unescape
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
from tempfile import NamedTemporaryFile, TemporaryDirectory
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urljoin, urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request

if __package__:
    from . import project_files as project
else:
    import project_files as project

Failure, require, digest = project.Failure, project.require, project.digest

ROOT = Path(__file__).resolve().parents[1]
SCRATCH = ROOT / "tmp/revision/pages-helper"
OWNER = "Suanimath"
REPO = OWNER + "/morphisms-of-varieties"
REMOTE = f"https://github.com/{REPO}.git"
API = "repos/" + REPO
PAGES = API + "/pages"
MAIN = API + "/git/ref/heads/main"
BASE = "https://suanimath.github.io/morphisms-of-varieties/"
SOURCE = {"branch": "main", "path": "/"}
TITLE = "Morphisms of Varieties"
SITE_LIMIT, FILE_LIMIT = project.SITE_LIMIT, project.FILE_LIMIT
PDF_TITLES = {
    "pdf/Morphisms-of-Varieties.pdf": "Morphisms of Varieties",
    "pdf/Pullback-Fibres.pdf": "Pullback Fibres of Morphisms of Varieties",
}
PDFS = set(PDF_TITLES)
TOP = {".nojekyll", "README.md", "robots.txt", "sitemap.xml"}
TOP.update(s + ".html" for s in (
    "index 404 about search contents bibliography tags paths glossary references downloads "
    "index-terms").split())
TAG = re.compile(r"tag/MV[0-9]{4,6}/index\.html")
ASSETS = {
    "assets/reader.js", "assets/reader.css", "assets/mark.svg", "assets/search-index.js",
    "assets/math/katex.min.css", "assets/math/LICENSE",
    "assets/fonts/source-sans-3.LICENSE.txt", "assets/fonts/source-serif-4.LICENSE.txt",
}
FONT = re.compile(
    r"assets/(?:math/fonts/KaTeX_[A-Za-z0-9_-]+|fonts/source-(?:sans-3|serif-4)-[A-Za-z0-9_-]+)\.woff2")
DIRECTORIES = {"tag", "pdf", "assets", "assets/fonts", "assets/math", "assets/math/fonts"}
SUSPICIOUS = re.compile(
    r"(?:^|[/_.-])(?:secret|password|credentials?|private|oauth|token|keyring|"
    r"node_modules|backup|tmp|test|draft|config|debug|\.env)(?=$|[/_.-])", re.I)
LEAK = re.compile(
    rb"(?:file://(?=[\w/])|(?:https?:)?//(?:localhost|127\.0\.0\.1|\[::1\])(?=[:/\s])|"
    rb"(?<![a-z0-9])/(?:home|users|private/(?:tmp|var)|tmp|mnt|root|opt|var|usr|etc|volumes)/|"
    rb"\b[a-z]:[\\/](?:Users|Documents and Settings|Windows)[\\/]|"
    rb"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----|github_pat_[a-z0-9_]{20,}|"
    rb"\bgh[pousr]_[a-z0-9_]{20,}|sk-(?:proj-)?[a-z0-9_-]{30,}|"
    rb"\b(?:gh_token|github_token|oauth_token|client_secret|api_key)\s*['\"]?\s*[:=]|"
    rb"\bauthorization:\s*(?:bearer|token|basic)\s+|"
    rb"https?://[^\s/<>\"']+:[^\s/<>\"']+@|"
    rb"revised-manuscript\.pdf|FQ-automorphisms-Main\.pdf|\.text" rb"Clipping)", re.I)
HAN = re.compile(r"[\u3400-\u9fff]")
LINK = re.compile(
    r"""<(a|link|img|script|source|form|iframe|base)\b[^>]*?\s(?:href|src|action)\s*=\s*"""
    r"""(?:(["'])(.*?)\2|([^\s"'=<>]+))""", re.I | re.S)
CSS_URL = re.compile(r"""url\(\s*['"]?([^)'"\s]+)['"]?\s*\)""", re.I)
SHA = re.compile("[a-f0-9]{40}")


class Pending(Failure):
    """The deployment might not be visible yet."""


def public_text(data, name, english=False, allow_names=False):
    def safe(content):
        # A privacy rule can mention a filename without distributing the manuscript.
        return not LEAK.search(project.ORIGINAL_NAME.sub(b"", content) if allow_names else content)
    require(safe(data), f"Private material or a local address in {name}")
    try:
        value = data.decode("utf-8")
    except UnicodeDecodeError:
        raise Failure(f"Expected UTF-8 text in {name}") from None
    require("\0" not in value, f"Binary content in {name}")
    if english:
        require(not HAN.search(value), f"Check the language of {name}")
    if b"%" in data or b"&" in data or b"\\/" in data:
        decoded = unquote(unescape(value)).replace("\\/", "/")
        require(decoded == value or safe(decoded.encode()),
                f"Encoded private reference in {name}")
    return value


def check_pdf(data, name, oid):
    """Pin both books at the website root to their checked local editions."""
    expected = ROOT / "output" / name
    require(expected.is_file() and not any(p.is_symlink() for p in (expected, *expected.parents))
            and oid == digest(expected.read_bytes()),
            f"Rebuild the release after checking output/{name}. Its bytes must match the site copy")
    inspect_pdf(data, name, title=PDF_TITLES[name], english=True)


def inspect_pdf(data, name, *, title=None, english=False, allow_names=False):
    require(data.startswith(b"%PDF-"), f"Unapproved PDF in {name}")
    require(not LEAK.search(project.ORIGINAL_NAME.sub(b"", data) if allow_names else data),
            f"Private PDF metadata in {name}")
    offline_env = {"PATH": os.environ["PATH"], "LC_ALL": "C"}
    for command in (["pdfinfo", "-"], ["pdfinfo", "-url", "-"],
                    ["pdftotext", "-nopgbrk", "-enc", "UTF-8", "-", "-"]):
        result = subprocess.run(command, input=data, capture_output=True, timeout=90,
                                env=offline_env)
        require(not result.returncode, f"Could not inspect {name} with {command[0]}")
        require(allow_names or not project.ORIGINAL_NAME.search(result.stdout),
                f"Private manuscript filename in {name}. Rebuild the public bibliography and PDF.")
        text = public_text(result.stdout, name, english=english, allow_names=allow_names)
        if command == ["pdfinfo", "-"]:
            require(not title or re.search(r"^Title:\s+" + re.escape(title) + r"\b", text, re.M),
                    f"Unexpected PDF title in {name}")
            require(re.search(r"^JavaScript:\s+no\b", text, re.M) and
                    re.search(r"^Encrypted:\s+no\b", text, re.M), f"Active or encrypted PDF in {name}")
    require(text.strip(), f"No readable text in {name}")
    # Unlike pdfinfo, pdfdetach needs a seekable filename, even on Linux.
    SCRATCH.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=SCRATCH, suffix=".pdf") as scratch:
        scratch.write(data)
        scratch.flush()
        attachments = subprocess.run(["pdfdetach", "-list", scratch.name],
                                     capture_output=True, timeout=30, env=offline_env)
    require(not attachments.returncode and attachments.stdout.startswith(b"0 embedded files"),
            f"Unexpected PDF attachment in {name}")


def allowed(name):
    return name in TOP or name in PDFS or name in ASSETS or TAG.fullmatch(name) or FONT.fullmatch(name)


def paths(site):
    """Reject every unlisted entry. Never follow links to files outside the site."""
    site = site.absolute()
    require(site.is_dir() and not any(p.is_symlink() for p in (site, *site.parents)),
            "Expected a regular, non-symlink site directory")
    seen, total = set(), 0
    for path in sorted(site.rglob("*")):
        name = path.relative_to(site).as_posix()
        require(not LEAK.search(name.encode()) and
                re.fullmatch(r"[a-zA-Z0-9/._-]+", name), "Unsafe path in the site")
        metadata = path.lstat()
        require(not stat.S_ISLNK(metadata.st_mode), f"Symlink in site at {name}")
        require(not SUSPICIOUS.search(name) and name.lower() not in seen,
                f"Unexpected or duplicate name in site at {name}")
        seen.add(name.lower())
        if stat.S_ISDIR(metadata.st_mode):
            require(name in DIRECTORIES or re.fullmatch(r"tag/MV[0-9]{4,6}", name),
                    f"Unlisted directory {name}")
            continue
        require(stat.S_ISREG(metadata.st_mode), f"Non-regular file in site at {name}")
        require(allowed(name), f"Unlisted file {name}")
        require(metadata.st_size <= FILE_LIMIT, f"GitHub file size limit exceeded by {name}")
        total += metadata.st_size
        require(total <= SITE_LIMIT, "This site is larger than the GitHub Pages limit")
        yield name, path


def local_target(name, raw, resource=False):
    raw = unescape(raw).strip()
    if raw.startswith(("data:image/", "data:font/")) and resource:
        return None
    require("\\" not in raw and not raw.startswith("//"), f"Ambiguous URL in {name}")
    target = urlsplit(urljoin(BASE + name, raw))
    require(target.scheme in {"https", "http"} and not target.username and not target.password,
            f"Unsafe link scheme or credentials in {name}")
    root = urlsplit(BASE)
    if target.netloc.lower() != root.netloc:
        require(not resource, f"External resource in {name}")
        return None
    require(target.path.startswith(root.path), f"Link leaves the project subpath in {name}")
    tail = unquote(target.path[len(root.path):])
    require(".." not in PurePosixPath(tail).parts, f"Invalid project path in {name}")
    return tail + "index.html" if not tail or tail.endswith("/") else tail


def audit(site, stage=None, *, site_only=False, include_originals=False):
    """Return a release fingerprint. Copy the exact bytes checked when staging."""
    require(not (site_only and include_originals), "The manuscript supplement requires the project")
    entries, links, total = {}, {}, 0
    pdf_errors = []
    for name, path in paths(site):
        data = path.read_bytes()
        sha = digest(data)
        total += len(data)
        require(len(data) <= FILE_LIMIT and total <= SITE_LIMIT, "The site changed during audit")
        if name in PDFS:
            try:
                check_pdf(data, name, sha)
            except Failure as exc:
                if stage is not None:
                    raise
                # Continue the offline URL audit even when a draft PDF is stale.
                pdf_errors.append(str(exc))
        elif path.suffix == ".woff2":
            require(data.startswith(b"wOF2") and not LEAK.search(data),
                    f"Unrecognized media in {name}")
        else:
            is_page = name.endswith(".html")
            src = public_text(data, name, english=is_page or name in {"README.md", "assets/search-index.js"},
                              allow_names=include_originals)
            if name == ".nojekyll":
                require(not data.strip(), "The .nojekyll marker must be empty")
            elif is_page:
                require(re.search(r"<html\b", src, re.I), f"Missing HTML document in {name}")
                require("in preparation</span>" not in src and "Reference under review." not in src
                        and "katex-error" not in src, f"Unfinished text or formula in {name}")
                for kind, _, quoted, bare in LINK.findall(src):
                    require(kind.lower() not in {"iframe", "base"}, f"Unexpected HTML in {name}")
                    dest = local_target(name, quoted or bare, kind.lower() != "a")
                    if dest:
                        links.setdefault(dest, name)
            elif name.endswith(".css"):
                for raw in CSS_URL.findall(src):
                    dest = local_target(name, raw, resource=True)
                    if dest:
                        links.setdefault(dest, name)
        entries[name] = (sha, len(data))
        if stage is not None:
            target = stage / name
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as output:
                output.write(data)
    for needed in sorted(TOP | PDFS | ASSETS):
        require(needed in entries, f"Missing {needed}")
    require(any(TAG.fullmatch(k) for k in entries), "Missing stable tag pages")
    for dest, source in links.items():
        require(dest in entries or project.managed_path(dest),
                f"Unresolved local URL in {source} to {dest}")
    require(all(name in links for name in entries if FONT.fullmatch(name)),
            "A bundled font has no local reference")
    largest = max(entries, key=lambda name: entries[name][1])
    count = sum(1 for name in entries if TAG.fullmatch(name))
    print(f"Scanned {len(entries)} files, {count} tag pages, {total / 1e6:.1f} MB, "
          f"{len(links)} local destinations.\nLargest file {largest} "
          f"({entries[largest][1] / 1024**2:.2f} MiB).", flush=True)
    require(not pdf_errors, ". ".join(pdf_errors))
    if site_only:
        return entries
    release = project.assemble(ROOT, entries, stage, include_originals, public_text, inspect_pdf)
    for dest, source in links.items():
        require(dest in release, f"Unresolved project URL in {source} to {dest}")
    return release


def environment():
    """Isolate the Git checkout and keep CLI diagnostics free of credentials."""
    env = {k: v for k, v in os.environ.items()
           if not k.startswith("GIT_") and k not in {"GH_DEBUG", "GH_REPO", "GH_HOST"}}
    env.update(GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1", GH_PAGER="cat",
               GIT_TERMINAL_PROMPT="0", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_CONFIG_NOSYSTEM="1", LC_ALL="C")
    return env


def github(path, payload=None, missing=False, timeout=45):
    """Use gh for authentication. Only status codes are included in errors."""
    method = "GET" if payload is None else "POST"
    command = ["gh", "api", "--hostname", "github.com", "--method", method,
               "-H", "Accept: application/vnd.github+json",
               "-H", "X-GitHub-Api-Version: 2026-03-10", path]
    body = None
    if payload is not None:
        command += ["--input", "-"]
        body = json.dumps(payload).encode()
    try:
        proc = subprocess.run(command, capture_output=True, input=body, env=environment(),
                              timeout=timeout)
    except subprocess.TimeoutExpired:
        raise Pending(f"GitHub API timeout on {method} {path}") from None
    if proc.returncode:
        m = re.search(rb"(?:HTTP |\"status\":\s*\"?)([45]\d\d)", proc.stderr + proc.stdout)
        status = m[1].decode() if m else "connection or authorization failure"
        if missing and status == "404":
            return None
        error = Pending if not m or status.startswith("5") or status == "429" else Failure
        raise error(f"GitHub API {method} {path} failed ({status})")
    try:
        result = json.loads(proc.stdout)
    except (json.JSONDecodeError, UnicodeError):
        raise Failure(f"Unexpected GitHub API response for {path}") from None
    require(isinstance(result, dict), f"Unexpected GitHub API response for {path}")
    return result


def check_settings(page):
    require(isinstance(page, dict) and page.get("source") == SOURCE
            and page.get("build_type", "legacy") == "legacy"
            and not page.get("cname") and page.get("public", True) is True,
            "Existing Pages settings differ from the authorized public main / configuration")
    if page.get("html_url"):
        parsed = urlsplit(page["html_url"])
        require(parsed.netloc.lower() == urlsplit(BASE).netloc and
                parsed.path.rstrip("/") == urlsplit(BASE).path.rstrip("/"),
                "Unexpected Pages domain or path")


def git(directory, *args, data=None, identity=None):
    env = environment()
    env["GIT_CEILING_DIRECTORIES"] = str(directory.absolute().parent)
    if identity:
        env.update(GIT_AUTHOR_NAME=TITLE, GIT_COMMITTER_NAME=TITLE,
                   GIT_AUTHOR_EMAIL=identity, GIT_COMMITTER_EMAIL=identity)
    command = [
        "git", "-C", str(directory), "-c", "credential.helper=",
        "-c", "credential.https://github.com.helper=!gh auth git-credential",
        "-c", "core.hooksPath=" + os.devnull, "-c", "core.attributesFile=" + os.devnull,
        "-c", "core.autocrlf=false", "-c", "fetch.fsckObjects=true",
        "-c", "http.followRedirects=false", "-c", "commit.gpgSign=false", *args]
    try:
        proc = subprocess.run(command, input=data, env=env, capture_output=True, timeout=450)
    except subprocess.TimeoutExpired:
        raise Failure(f"Git {args[0]} timed out. Check the public branch before retrying.") from None
    require(proc.returncode == 0, f"Git {args[0]} failed. Check access and the current main branch.")
    return proc.stdout


def message(tree, parent):
    return (f"Publish the {TITLE} reference\n\n"
            f"MV-Pages: 1\nMV-Tree: {tree}\nMV-Parent: {parent or 'root'}\n").encode()


def check_history(directory, head, identity, entries):
    """Reject hand-edited, merged, or otherwise unrecognized publishing history."""
    who = (TITLE + " <" + identity + ">").encode()
    revisions = git(directory, "rev-list", "--parents", head).decode().splitlines()
    expected = head
    for row in revisions:
        fields = row.split()
        require(fields and fields[0] == expected and len(fields) <= 2,
                "Remote history includes an unexpected merge or ancestor")
        expected = fields[1] if len(fields) == 2 else ""
        commit = git(directory, "cat-file", "commit", fields[0])
        header, _, body = commit.partition(b"\n\n")
        info = header.splitlines()
        tree = info[0].removeprefix(b"tree ").decode("ascii")
        require(SHA.fullmatch(tree) and
                any(line.startswith(b"author " + who + b" ") for line in info) and
                any(line.startswith(b"committer " + who + b" ") for line in info) and
                body == message(tree, expected),
                "Remote main contains an unmanaged commit. No changes were sent.")
    require(not expected, "Incomplete remote history")
    files = git(directory, "ls-tree", "-r", "--name-only", "-z", head)
    for old in files.decode().rstrip("\0").split("\0"):
        require(project.managed_path(old) or (allowed(old) and not SUSPICIOUS.search(old)),
                "Remote main contains files outside the publication list")
        if old.endswith((".pdf", ".html")):
            require(old in entries, "The update would remove a published document or stable URL")


def staged_blobs(stage, entries):
    """Match the staged copy to its public checksums and calculate the expected Git blob IDs."""
    require(project.MANIFEST in entries, "The project inventory is missing")
    folders = {str(parent) for name in entries for parent in PurePosixPath(name).parents}
    blobs = {}
    for path in stage.rglob("*"):
        name = path.relative_to(stage).as_posix()
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            require(name in folders, "Unexpected directory in the release")
            continue
        require(stat.S_ISREG(mode) and name in entries, "Unexpected files in the release directory")
        body = path.read_bytes()
        require((digest(body), len(body)) == entries[name],
                "Unexpected files or changed bytes in the release directory")
        if name == project.MANIFEST:
            require(body == project.file_list(entries), "The public file list is inconsistent")
        # GitHub repositories use Git's standard SHA-1 object format. The public list uses SHA-256.
        oid = hashlib.sha1(f"blob {len(body)}\0".encode(), usedforsecurity=False)
        oid.update(body)
        blobs[name] = oid.hexdigest()
    require(set(blobs) == set(entries), "Files disappeared during release staging")
    return blobs


def verify_tree(stage, tree, blobs):
    rows = git(stage, "ls-tree", "-r", "-z", tree).decode("utf-8").rstrip("\0").split("\0")
    actual = {}
    for row in rows:
        head, _, name = row.partition("\t")
        mode, kind, oid = head.split()
        require(mode == "100644" and kind == "blob" and name not in actual,
                "Unexpected file type, permissions or duplicate path in the Git tree")
        actual[name] = oid
    require(actual == blobs, "Git tree differs from the approved file list or content")
    print(f"Verified {len(blobs)} Git blobs in tree {tree}.", flush=True)


def publish_tree(stage, entries, identity, *, require_empty=False):
    """The checkout is new. No user's worktree or Git index is accessed."""
    require(stage.parent == SCRATCH and not (stage / ".git").exists(),
            "Expected a freshly staged release under the tool's temporary directory")
    blobs = staged_blobs(stage, entries)
    git(stage, "init", "-q", "--object-format=sha1", "--initial-branch=main", ".")
    git(stage, "add", "--all", "--", ".")
    tree = git(stage, "write-tree").decode().strip()
    verify_tree(stage, tree, blobs)
    git(stage, "remote", "add", "origin", REMOTE)
    remote = git(stage, "ls-remote", "--refs", "origin").decode().splitlines()
    require(not require_empty or not remote,
            "Cannot confirm main as the default branch of the existing repository")
    parent = ""
    if remote:
        main = [line.split()[0] for line in remote if line.endswith("\trefs/heads/main")]
        require(len(main) == 1 and SHA.fullmatch(main[0]), "Expected empty repository or main")
        parent = main[0]
        git(stage, "fetch", "--no-tags", "--no-recurse-submodules", "origin", "refs/heads/main")
        require(git(stage, "rev-parse", "FETCH_HEAD").decode().strip() == parent,
                "Remote main moved during the audit")
        check_history(stage, parent, identity, entries)
    if parent and git(stage, "rev-parse", parent + "^{tree}").decode().strip() == tree:
        current = git(stage, "ls-remote", "--refs", "origin", "refs/heads/main").decode()
        require(current.startswith(parent + "\t"), "Remote main moved during the audit")
        print("Remote main already contains this edition.", flush=True)
        return parent
    args = ["commit-tree", tree]
    if parent:
        args += ["-p", parent]
    commit = git(stage, *args, data=message(tree, parent), identity=identity).decode().strip()
    require(SHA.fullmatch(commit), "Missing local release commit")
    git(stage, "push", "--porcelain", "origin", commit + ":refs/heads/main")
    current = git(stage, "ls-remote", "--refs", "origin", "refs/heads/main").decode()
    require(current.startswith(commit + "\t"), "Remote main differs after the push")
    print(f"Published https://github.com/{REPO}/commit/{commit}", flush=True)
    return commit


def deploy(stage, entries):
    account = github("user")
    require(account.get("login", "").lower() == OWNER.lower() and
            isinstance(account.get("id"), int), "Sign in with the repository owner's GitHub account")
    repo = github(API)
    default = repo.get("default_branch")
    require(repo.get("full_name", "").lower() == REPO.lower() and
            default in ("main", None, "") and repo.get("private") is False and
            repo.get("permissions", {}).get("push", True) is True and
            not any(repo.get(k) for k in ("archived", "disabled", "fork")),
            "Expected the designated, public and writable GitHub repository on main")
    # Metadata can lag behind a new installation. Inspect the live source before touching main.
    page = github(PAGES, missing=True)
    if page is not None:
        check_settings(page)
        require(default == "main", "Could not confirm the default branch for the existing site")
    else:
        require(repo.get("has_pages") is False, "Could not establish the existing Pages settings")
        require(repo.get("permissions", {}).get("admin", True) is True, "Pages administration required")
    identity = f"{account['id']}+{OWNER}@users.noreply.github.com"
    # An unborn branch can lack a default in metadata. Only a ref-free repository qualifies.
    commit = publish_tree(stage, entries, identity, require_empty=not default)
    if page is None:
        try:
            page = github(PAGES, {"build_type": "legacy", "source": SOURCE})
        except Failure:
            # A concurrent enablement or a timed-out response can leave the site already set up.
            page = github(PAGES, missing=True)
            if page is None:
                raise
        check_settings(page)
        print("Confirmed GitHub Pages from main at the repository root.", flush=True)
    return commit


def build_ready(commit, timeout):
    deadline = time.monotonic() + timeout
    page = github(PAGES, missing=True, timeout=timeout)
    if page is None:
        raise Pending("Waiting for the Pages configuration")
    check_settings(page)
    build = github(PAGES + "/builds/latest", missing=True, timeout=max(1, deadline - time.monotonic()))
    if build:
        if build.get("commit") != commit:
            raise Pending("Waiting for the new Pages build")
        state = build.get("status")
        require(state != "errored", "GitHub Pages reported a failed build for the new commit")
        if state != "built":
            raise Pending("GitHub Pages is building the new edition")
    else:
        require(page.get("status") != "errored", "GitHub Pages reported a failed deployment")
        if page.get("status") != "built":
            raise Pending("Waiting for GitHub Pages to serve the site")


class NoRedirect(HTTPRedirectHandler):
    """Release URLs must be publicly readable at their intended paths."""
    def redirect_request(self, *args):
        return None


def sample_paths(entries):
    tags = sorted(k for k in entries if TAG.fullmatch(k))
    assets = sorted(k for k in entries if k.startswith("assets/") and
                    k.endswith((".css", ".js", "KaTeX_Main-Regular.woff2",
                                                        "source-serif-4-latin-wght-normal.woff2")))
    samples = [project.MANIFEST, "project/output/SHA256SUMS", "project/output/研究导读.md",
               "project/output/pdf/Research-Guide.pdf", "project/theory/Pullback-Fibres.tex",
               "project/output/" + project.FULL + ".zip", "project/output/" + project.WEB + ".zip",
               *("project/" + name for name in sorted(project.ORIGINALS))]
    return list(dict.fromkeys(["index.html", "contents.html", "search.html", "downloads.html",
                               "bibliography.html", tags[0], tags[len(tags)//2], tags[-1],
                               *assets, *sorted(PDFS.intersection(entries)),
                               *(name for name in samples if name in entries)]))


def check_public(name, fingerprint, timeout):
    path = name.removesuffix("index.html") if name.endswith("/index.html") or name == "index.html" else name
    sha, size = fingerprint
    request = Request(BASE + quote(path), headers={"Accept-Encoding": "identity", "Cache-Control": "no-cache",
                                           "User-Agent": "Morphisms-of-Varieties-Release-Check"})
    try:
        with build_opener(NoRedirect).open(request, timeout=timeout) as response:
            if response.status != 200 or response.url != request.full_url:
                raise Pending(f"Unexpected HTTP response for {name}")
            if getattr(response, "headers", {}).get("Content-Encoding") == "gzip":
                with gzip.GzipFile(fileobj=response) as expanded:
                    data = expanded.read(size + 1)
            else:
                data = response.read(size + 1)
    except HTTPError as error:
        raise Pending(f"Public request returned HTTP {error.code} for {name}") from None
    except (OSError, URLError, HTTPException, EOFError):
        raise Pending(f"Network request failed for {name}") from None
    if len(data) != size or digest(data) != sha:
        raise Pending(f"Public bytes differ for {name}")


def verify(entries, timeout, commit=None):
    deadline = time.monotonic() + timeout
    remaining = sample_paths(entries)
    expected = commit
    pending = ""
    while time.monotonic() < deadline:
        try:
            if commit:
                build_ready(commit, min(30, max(1, deadline - time.monotonic())))
                print("GitHub Pages reports a completed build.", flush=True)
                commit = None
            while remaining and time.monotonic() < deadline:
                name = remaining[0]
                check_public(name, entries[name], min(30, max(1, deadline - time.monotonic())))
                print(f"HTTP 200, SHA-256 matched {name}", flush=True)
                remaining.pop(0)
            if not remaining:
                if expected:
                    current = github(API, timeout=min(30, max(1, deadline - time.monotonic())))
                    if current.get("default_branch") in (None, ""):
                        raise Pending("Waiting for GitHub to confirm the default branch")
                    require(current.get("default_branch") == "main" and current.get("private") is False
                            and current.get("full_name", "").lower() == REPO.lower(),
                            "Repository identity, visibility or default branch changed during rollout")
                    ref = github(MAIN, timeout=min(30, max(1, deadline - time.monotonic())))
                    target = ref.get("object", {})
                    require(ref.get("ref") == "refs/heads/main" and target.get("type") == "commit"
                            and target.get("sha") == expected,
                            "Remote main changed during the rollout. Review the repository.")
                print("Verified " + BASE, flush=True)
                return
        except Pending as error:
            if pending != str(error):
                pending = str(error)
                print(pending + ". Retrying within the rollout timeout.", flush=True)
            time.sleep(min(12, max(0, deadline - time.monotonic())))
    raise Failure("Timed out waiting for the release. " + (pending or "Remaining public checks incomplete."))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    operation = parser.add_mutually_exclusive_group()
    operation.add_argument("--dry-run", action="store_true", help="Audit locally only (default)")
    operation.add_argument("--publish", action="store_true", help="Push the approved site and check Pages")
    operation.add_argument("--verify-live", action="store_true",
                           help="Check public bytes without authentication")
    parser.add_argument("--include-originals", action="store_true",
                        help="Include both authorized original PDFs and research drafts")
    parser.add_argument("--site-only", action="store_true",
                        help="Audit or verify only the website at the repository root")
    parser.add_argument("--list-files", action="store_true",
                        help="Print the SHA-256 list for all files in this release")
    parser.add_argument("--site", type=Path, default=ROOT/"output/site", help="Compiled public directory")
    parser.add_argument("--timeout", type=int, default=600, help="Seconds allowed for rollout verification")
    args = parser.parse_args(argv)
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    if args.site_only and (args.publish or args.include_originals):
        parser.error("--site-only is a read-only mode without the manuscript supplement")
    def prepare(stage=None):
        entries = audit(args.site, stage, site_only=args.site_only, include_originals=args.include_originals)
        if args.list_files:
            print(project.file_list(entries).decode("utf-8"), end="")
        return entries
    if args.publish:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=SCRATCH, prefix="release-") as tmp:
            stage = Path(tmp)
            entries = prepare(stage)
            commit = deploy(stage, entries)
        verify(entries, args.timeout, commit)
    else:
        entries = prepare()
        if args.verify_live:
            verify(entries, args.timeout)
        else:
            print("Offline audit only. No GitHub requests were made.")


if __name__ == "__main__":
    try:
        main()
    except (Failure, OSError, ValueError, subprocess.TimeoutExpired) as err:
        print("Release stopped.", err if isinstance(err, Failure)
              else f"Check the input and local tools ({type(err).__name__}).", file=sys.stderr)
        sys.exit(1)
