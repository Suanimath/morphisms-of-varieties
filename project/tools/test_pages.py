"""Exercise both kinds of publication against a local bare Git fixture only."""
from contextlib import redirect_stdout
import gzip
from io import BytesIO, StringIO
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import unquote
from zipfile import ZipFile, ZipInfo

if __package__:
    from . import pages
else:
    import pages
project = pages.project


def small_pdf(words, title="Morphisms of Varieties"):
    """Create a genuine one-page PDF without copying an existing manuscript."""
    text = b"BT /F1 12 Tf 20 100 Td (" + words.encode() + b") Tj ET\n"
    parts = [b"<< /Type /Catalog /Pages 2 0 R >>",
             b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
             b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 400 150] "
             b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
             b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
             b"<< /Length %d >>\nstream\n" % len(text) + text + b"endstream",
             b"<< /Title <FEFF" + title.encode("utf-16be").hex().encode() + b"> >>"]
    body, xref = b"%PDF-1.4\n", b"xref\n0 7\n0000000000 65535 f \n"
    for i, part in enumerate(parts, 1):
        xref += b"%010d 00000 n \n" % len(body)
        body += b"%d 0 obj\n" % i + part + b"\nendobj\n"
    return (body + xref + b"trailer << /Root 1 0 R /Info 6 0 R /Size 7 >>\nstartxref\n" +
            str(len(body)).encode() + b"\n%%EOF\n")


class LocalGitHub:
    """An in-memory REST double. It knows nothing about any GitHub account."""
    def __init__(self, bare):
        self.bare = bare
        self.page = None
        self.build = None
        self.calls = []
        self.has_pages = None
        self.default_branch = "main"
        self.conflict = False
        self.head = None

    def __call__(self, path, payload=None, **_):
        self.calls.append((path, payload))
        if path == "user":
            return {"login": pages.OWNER, "id": 123}
        if path == pages.API:
            return {"full_name": pages.REPO, "private": False, "default_branch": self.default_branch,
                    "has_pages": bool(self.page) if self.has_pages is None else self.has_pages}
        if path == pages.MAIN:
            head = self.head or pages.git(self.bare, "rev-parse", "main").decode().strip()
            return {"ref": "refs/heads/main", "object": {"type": "commit", "sha": head}}
        if path == pages.PAGES:
            if payload:
                assert payload == {"build_type": "legacy", "source": {"branch": "main", "path": "/"}}
                assert self.page is None
                self.default_branch = "main"
                self.page = dict(payload, public=True, html_url=pages.BASE, status="built")
                if self.conflict:
                    raise pages.Failure("GitHub API conflict (409)")
            return self.page
        if path == pages.PAGES + "/builds/latest":
            return self.build
        raise AssertionError("Unexpected API call")


class PagesTests(unittest.TestCase):
    def setUp(self):
        pages.SCRATCH.mkdir(parents=True, exist_ok=True)
        folder = TemporaryDirectory(dir=pages.SCRATCH)
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.bare = self.root / "local fixture.git"
        self.site = self.root / "public site"
        self.host = LocalGitHub(self.bare)
        self.requests = []
        self.sample = "tag/MV0001/index.html"
        self.pdf = "pdf/Morphisms-of-Varieties.pdf"
        # These fixtures never need inherited credentials or a live API.
        for fixture in (
            patch.dict(os.environ, {"PATH": os.environ["PATH"], "HOME": str(self.root)}, clear=True),
            patch.multiple(pages, ROOT=self.root, SCRATCH=self.root/"release scratch",
                           REMOTE=str(self.bare), github=self.host),
            patch.object(pages, "build_opener", return_value=self),
            redirect_stdout(StringIO()),
        ):
            fixture.__enter__()
            self.addCleanup(fixture.__exit__, None, None, None)
        pages.git(self.root, "init", "--bare", "-q", "-b", "main", str(self.bare))
        for filename in pages.TOP | pages.ASSETS:
            self.put(filename, '<html lang="en"><a href="tag/MV0001/">Tag</a>'
                     '<link rel="stylesheet" href="assets/reader.css"></html>'
                     if filename.endswith(".html") else "")
        self.put(self.sample, '<html lang="en"><a href="../../contents.html">Contents</a>'
                 '<a href="../../pdf/Morphisms-of-Varieties.pdf#page=1">PDF</a></html>')
        self.put("README.md", "A fixture.\n")
        self.put("assets/reader.css", "body { color: black }")
        self.put("assets/math/katex.min.css", "src:url(fonts/KaTeX_Main-Regular.woff2)")
        self.put("assets/math/fonts/KaTeX_Main-Regular.woff2", b"wOF2fixture")
        (self.root/"output/pdf").mkdir(parents=True)
        for filename, title in pages.PDF_TITLES.items():
            book = small_pdf("The study of maps", title)
            (self.root/"output"/filename).write_bytes(book)
            self.put(filename, book)
        for name in project.ESSENTIAL:
            self.source(name, b"Sample source\n")
        for name, title in project.OTHER_BOOKS.items():
            self.source("output/" + name, small_pdf("Other books", title))
        self.source("output/研究导读.md", "导读".encode())
        self.source(project.DRAFT, b"Early notes")
        self.source("theory/notes/note.md", b"Proof draft")
        self.source("tools/pages.py", b'blocked = "revised-manuscript.pdf"')
        for name in project.ORIGINALS:
            self.source(name, small_pdf("Author manuscript", "Early manuscript"))
        self.package(project.FULL, {"README.md": (self.root/"README.md").read_bytes()})
        self.package(project.GENERAL, {"General-Theory.tex": b"Sample source\n"})
        self.package(project.TEXTBOOK, {"Morphisms-of-Varieties.tex": b"Sample source\n"})
        self.web_zip()
        self.stamps()

    def source(self, name, content):
        path = self.root/name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        return path

    def package(self, bundle, bodies):
        with ZipFile(self.root/"output"/(bundle+".zip"), "w") as package:
            for name, data in bodies.items():
                package.writestr(ZipInfo(bundle + "/" + name), data)
            checks = {name: (pages.digest(data), len(data)) for name, data in bodies.items()}
            package.writestr(ZipInfo(bundle + "/SHA256SUMS"), project.file_list(checks))

    def web_zip(self):
        with ZipFile(self.root/"output"/(project.WEB+".zip"), "w") as z:
            for path in sorted(self.site.rglob("*")):
                if path.is_file() and not path.is_symlink():
                    name = path.relative_to(self.site).as_posix()
                    z.writestr(ZipInfo("Morphisms-of-Varieties/"+name), path.read_bytes())

    def stamps(self):
        expected = {}
        for name in project.OUTPUTS - {"SHA256SUMS", project.WEB+".zip"}:
            path = self.root/"output"/name
            if path.is_file():
                expected[name] = (pages.digest(path.read_bytes()), path.stat().st_size)
        self.source("output/SHA256SUMS", project.file_list(expected))

    def put(self, name, content):
        path = self.site / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode())
        return path

    def open(self, request, timeout):
        self.assertGreater(timeout, 0)
        self.assertFalse(request.has_header("Authorization"))
        url = request.full_url
        self.assertTrue(url.startswith(pages.BASE))
        name = unquote(url.removeprefix(pages.BASE))
        if not name or name.endswith("/"):
            name += "index.html"
        self.requests.append(name)
        if name.startswith(project.PREFIX) and self.host.calls:
            data = pages.git(self.bare, "show", "main:"+name)
        elif name == project.MANIFEST:
            data = self.expected_list
        elif name.startswith(project.PREFIX):
            data = (self.root/name.removeprefix(project.PREFIX)).read_bytes()
        else:
            data = (self.site/name).read_bytes()
        stream = BytesIO(data)
        stream.url, stream.status = url, 200
        return stream

    def publish(self, *extra):
        self.web_zip()
        self.stamps()
        pages.main(["--site", str(self.site), "--publish", "--timeout", "5", *extra])
        return pages.git(self.bare, "rev-parse", "main").decode().strip()

    def test_audit_and_readonly_modes(self):
        pages.main(["--site", str(self.site)])
        self.assertEqual(self.requests, [])
        self.expected_list = project.file_list(pages.audit(self.site))
        pages.main(["--verify-live", "--site", str(self.site)])
        self.assertEqual(self.host.calls, [])
        self.assertIn(self.pdf, self.requests)
        self.assertIn(self.sample, self.requests)
        self.assertIn("assets/reader.css", self.requests)
        self.assertIn("assets/math/katex.min.css", self.requests)
        self.assertIn("assets/math/fonts/KaTeX_Main-Regular.woff2", self.requests)
        self.assertIn("assets/search-index.js", self.requests)
        self.assertIn(project.MANIFEST, self.requests)
        self.assertIn("project/output/研究导读.md", self.requests)

    def test_first_repeat_and_incremental_publication(self):
        initial = self.publish()
        self.assertEqual(self.publish(), initial)
        self.put("about.html", "<html>New material</html>")
        changed = self.publish()
        self.assertNotEqual(initial, changed)
        self.assertEqual(pages.git(self.bare, "rev-parse", changed+"^").decode().strip(), initial)
        self.assertEqual(pages.git(self.bare, "show", "main:about.html"), b"<html>New material</html>")
        self.assertEqual(len([call for call in self.host.calls if call[1]]), 1)
        self.assertFalse((self.site / ".git").exists())
        self.assertFalse(list(pages.SCRATCH.iterdir()))

    def test_first_project_release_preserves_the_original_website_history(self):
        # Create the managed site-only predecessor directly in this isolated bare repository.
        original = pages.audit(self.site, site_only=True)
        pages.git(self.bare, "--work-tree="+str(self.site), "add", "--all")
        tree = pages.git(self.bare, "write-tree").decode().strip()
        initial = pages.git(self.bare, "commit-tree", tree, data=pages.message(tree, ""),
                            identity="123+Suanimath@users.noreply.github.com").decode().strip()
        pages.git(self.bare, "update-ref", "refs/heads/main", initial)
        self.host.page = {"source": pages.SOURCE, "status": "built"}
        current = self.publish("--include-originals")
        self.assertEqual(pages.git(self.bare, "rev-parse", current+"^").decode().strip(), initial)
        listing = pages.git(self.bare, "show", "main:"+project.MANIFEST)
        files = pages.git(self.bare, "ls-tree", "-r", "--name-only", "-z", current)
        paths = set(files.decode().rstrip("\0").split("\0"))
        self.assertTrue(set(original) <= paths)
        self.assertIn("project/output/研究导读.md", paths)
        self.assertIn("project/theory/notes/note.md", paths)
        self.assertFalse(any(name.startswith("project/output/site/") for name in paths))
        expected = {}
        for name in paths - {project.MANIFEST}:
            body = pages.git(self.bare, "show", "main:"+name)
            expected[name] = pages.digest(body), len(body)
        self.assertEqual(listing, project.file_list(expected))
        self.assertFalse(any(payload for path, payload in self.host.calls))

    def test_supplement_is_explicit_and_checks_both_originals(self):
        first = pages.audit(self.site)
        self.assertIn("project/README.md", first)
        self.assertIn("project/tools/pages.py", first)
        self.assertNotIn("project/theory/notes/note.md", first)
        self.assertNotIn(project.PREFIX + project.DRAFT, first)
        for name in project.ORIGINALS:
            self.assertNotIn(project.PREFIX + name, first)
        release = pages.audit(self.site, include_originals=True)
        for name in project.ORIGINALS | {project.DRAFT, "theory/notes/note.md"}:
            self.assertIn(project.PREFIX + name, release)
        self.source("revised-manuscript.pdf", b"wrong bytes")
        with self.assertRaisesRegex(pages.Failure, "Unapproved PDF"):
            self.publish("--include-originals")
        self.assertEqual(self.host.calls, [])

    def test_source_and_manuscript_links_match_the_actual_release(self):
        self.put("downloads.html", '<html><a href="project/FILES.sha256">List</a>'
                 '<a href="project/revised-manuscript.pdf">Original</a></html>')
        self.web_zip()
        with self.assertRaises(pages.Failure):
            pages.audit(self.site)
        self.publish("--include-originals")
        self.assertIn("project/revised-manuscript.pdf", self.requests)

    def test_project_files_exclude_caches_and_refuse_leaks(self):
        self.source("tmp/build/log.txt", b"temporary")
        self.source("tools/__pycache__/ignored.pyc", b"binary")
        entries = pages.audit(self.site)
        self.assertFalse(any(name.startswith("project/tmp/") or "__pycache__" in name for name in entries))
        for path, text in (("tools/scratch.py", b"ghp_" + b"z"*32),
                           ("research/notes.md", b"file:" + b"///local"),
                           ("research/chat.md", b"chat"),
                           ("research/other.pdf", small_pdf("Unlisted work")),
                           ("web/.env", b"ignored?")):
            with self.subTest(path=path):
                p = self.source(path, text)
                with self.assertRaises(pages.Failure):
                    self.publish("--include-originals")
                p.unlink()
        (self.root/"tools/link.py").symlink_to(self.root/"README.md")
        with self.assertRaisesRegex(pages.Failure, "symbolic link"):
            self.publish()
        self.assertFalse(self.host.calls)

    def test_web_and_source_archives_must_match_the_release(self):
        self.put("about.html", "<html>Unsynchronized change</html>")
        with self.assertRaisesRegex(pages.Failure, "web ZIP|Rebuild"):
            pages.audit(self.site)
        self.web_zip()
        self.source("README.md", b"Changed after packaging")
        with self.assertRaisesRegex(pages.Failure, "Repack"):
            pages.audit(self.site)
        self.source("output/研究导读.md", b"An unrecorded revision")
        with self.assertRaisesRegex(pages.Failure, "Stale checksum"):
            pages.audit(self.site)

    def test_general_volume_and_static_assets_match_the_sources(self):
        self.source("theory/General-Theory.tex", b"New material")
        with self.assertRaisesRegex(pages.Failure, "Repack"):
            pages.audit(self.site)
        self.source("theory/General-Theory.tex", b"Sample source\n")
        self.source("web/assets/reader.css", b"new styling")
        with self.assertRaisesRegex(pages.Failure, "Rebuild the reader"):
            pages.audit(self.site)

    def test_archives_cannot_smuggle_drafts_originals_or_paths(self):
        for name in ("theory/notes/note.md", project.DRAFT, "../README.md", "revised-manuscript.pdf",
                     ".git/config", "tmp/output.tex", "/outside.tex"):
            with self.subTest(name=name):
                self.package(project.FULL, {name: b"text"})
                with self.assertRaises(pages.Failure):
                    self.publish("--include-originals")
        self.assertFalse(self.host.calls)

    def test_tree_comparison_detects_mutated_index_content(self):
        pages.SCRATCH.mkdir()
        with TemporaryDirectory(dir=pages.SCRATCH) as directory:
            folder = Path(directory)
            entries = pages.audit(self.site, folder)
            blobs = pages.staged_blobs(folder, entries)
            pages.git(folder, "init", "-q", "-b", "main")
            (folder/"project/README.md").write_text("Altered after audit")
            pages.git(folder, "add", "--all")
            tree = pages.git(folder, "write-tree").decode().strip()
            with self.assertRaisesRegex(pages.Failure, "tree differs"):
                pages.verify_tree(folder, tree, blobs)

    def test_owner_and_repository_are_fixed(self):
        owner = {"login": pages.OWNER, "id": 123}
        for replies in ([{"login": "other", "id": 123}],
                        [owner, {"full_name": "elsewhere", "private": False, "default_branch": "main"}],
                        [owner, {"full_name": pages.REPO, "private": True, "default_branch": "main"}],
                        [owner, {"full_name": pages.REPO, "private": False, "default_branch": "dev"}]):
            with self.subTest(replies=replies), patch.object(pages, "github", side_effect=replies):
                with self.assertRaises(pages.Failure):
                    self.publish()
        self.assertEqual(pages.git(self.bare, "branch", "--list"), b"")

    def test_unborn_default_branch_requires_an_empty_remote(self):
        self.host.default_branch = None
        initial = self.publish()
        self.assertEqual(self.host.default_branch, "main")
        self.host.default_branch = ""
        self.host.page = None
        self.put("about.html", "<html>Revised text</html>")
        with self.assertRaisesRegex(pages.Failure, "default branch"):
            self.publish()
        self.assertEqual(pages.git(self.bare, "rev-parse", "main").decode().strip(), initial)

    def test_many_pages_use_the_git_tree_and_a_bounded_http_sample(self):
        for n in range(2, 2102):
            self.put(f"tag/MV{n:04d}/index.html", "<html>Entry</html>")
        entries = pages.audit(self.site, site_only=True)
        sample = pages.sample_paths(entries)
        self.assertEqual(sum(bool(pages.TAG.fullmatch(path)) for path in entries), 2101)
        self.assertEqual([path for path in sample if pages.TAG.fullmatch(path)],
                         [self.sample, "tag/MV1051/index.html", "tag/MV2101/index.html"])
        self.assertLess(len(sample), 20)

    def test_file_and_site_size_limits_are_independent(self):
        # Sparse files let us check the real thresholds without reading a gigabyte of test data.
        with (self.site/"assets/search-index.js").open("wb") as f:
            f.truncate(pages.FILE_LIMIT + 1)
        with self.assertRaisesRegex(pages.Failure, "file size"):
            list(pages.paths(self.site))
        with (self.site/"assets/search-index.js").open("wb") as f:
            f.truncate(pages.FILE_LIMIT)
        list(pages.paths(self.site))
        for n in range(2, 11):
            with self.put(f"tag/MV{n:04d}/index.html", b"").open("wb") as f:
                f.truncate(pages.FILE_LIMIT)
        with self.assertRaisesRegex(pages.Failure, "Pages limit"):
            list(pages.paths(self.site))

    def test_git_environment_does_not_redirect_publication(self):
        unexpected = self.root / "other-repository"
        with patch.dict(os.environ, {"GIT_DIR": str(unexpected), "GIT_WORK_TREE": str(self.site),
                                     "GIT_TRACE": "1", "GH_DEBUG": "api"}):
            self.publish()
        self.assertFalse(unexpected.exists())
        self.assertFalse((self.site/".git").exists())
        author = pages.git(self.bare, "log", "-1", "--format=%an <%ae>")
        self.assertEqual(author.strip(), b"Morphisms of Varieties <123+Suanimath@users.noreply.github.com>")

    def test_unexpected_file_after_audit(self):
        pages.SCRATCH.mkdir()
        with TemporaryDirectory(dir=pages.SCRATCH) as directory:
            folder = Path(directory)
            entries = pages.audit(self.site, folder)
            (folder/"assets/reader.js").write_text("void 0")
            with self.assertRaisesRegex(pages.Failure, "Unexpected files"):
                pages.publish_tree(folder, entries, "fixture@example.invalid")
        self.assertEqual(pages.git(self.bare, "branch", "--list"), b"")

    def test_public_pdf_must_match_the_approved_edition(self):
        expected = self.root/"output"/self.pdf
        expected.write_bytes(small_pdf("Approved book"))
        with self.assertRaisesRegex(pages.Failure, "Rebuild"):
            self.publish()
        self.put(self.pdf, expected.read_bytes())
        self.publish()

    def test_missing_or_inappropriate_public_edition(self):
        expected = self.root/"output"/self.pdf
        expected.unlink()
        with self.assertRaisesRegex(pages.Failure, "Rebuild"):
            self.publish()
        for book, problem in [(small_pdf("A paper", "A different work"), "title"),
                              (small_pdf("See revised-manuscript.pdf"), "Private")]:
            expected.write_bytes(book)
            self.put(self.pdf, book)
            with self.assertRaisesRegex(pages.Failure, problem):
                self.publish()
        self.assertEqual(self.host.calls, [])

    def test_missing_font_is_not_a_working_site(self):
        (self.site/"assets/math/fonts/KaTeX_Main-Regular.woff2").unlink()
        with self.assertRaisesRegex(pages.Failure, "Unresolved local URL"):
            self.publish()
        self.assertEqual(self.host.calls, [])

    def test_unmanaged_commit_on_top_of_a_release(self):
        initial = self.publish()
        tree = pages.git(self.bare, "rev-parse", initial+"^{tree}").decode().strip()
        foreign = pages.git(self.bare, "commit-tree", tree, "-p", initial,
                            identity="fixture@example.invalid", data=b"manual edit\n").decode().strip()
        pages.git(self.bare, "update-ref", "refs/heads/main", foreign)
        self.put("index.html", "<html>Another update</html>")
        with self.assertRaisesRegex(pages.Failure, "unmanaged"):
            self.publish()
        self.assertEqual(pages.git(self.bare, "rev-parse", "main").decode().strip(), foreign)

    def test_removed_stable_tag_is_rejected(self):
        self.publish()
        (self.site / self.sample).unlink()
        self.put("tag/MV0002/index.html", "<html>Another topic</html>")
        for path in self.site.glob("*.html"):
            path.write_text(path.read_text().replace("MV0001", "MV0002"))
        with self.assertRaisesRegex(pages.Failure, "remove"):
            self.publish()

    def test_unexpected_pages_configuration(self):
        self.host.has_pages = False
        self.host.page = {"source": {"branch": "other", "path": "/"}}
        with self.assertRaisesRegex(pages.Failure, "settings"):
            self.publish()
        self.assertEqual(pages.git(self.bare, "branch", "--list"), b"")

    def test_existing_settings_must_be_readable(self):
        self.host.has_pages = True
        with self.assertRaisesRegex(pages.Failure, "existing Pages settings"):
            self.publish()
        self.assertEqual(pages.git(self.bare, "branch", "--list"), b"")

    def test_pages_creation_race_recovers_without_reposting(self):
        self.host.conflict = True
        self.publish()
        self.assertEqual(len([call for call in self.host.calls if call[1]]), 1)

    def test_external_change_during_rollout_is_reported(self):
        self.host.head = "a"*40
        with self.assertRaisesRegex(pages.Failure, "changed during"):
            self.publish()

    def test_link_and_private_text_preflight(self):
        for value in ("file:"+"///sample", "/"+"home"+"/sample"+"/secrets",
                      "ghp_" + "Q"*30, "revised-manuscript.pdf", "FQ-automorphisms-Main.pdf",
                      "github_pat_" + "q"*32, "https:"+"//user:pass@example.org/",
                      "https:/" + "/localhost:8888/", "not-for-publication%2F..%2F" + "%74mp%2F",
                      '<a href="/index.html">Root</a>', '<a href="nonexistent.html">Missing</a>',
                      '<a href="../../../index.html">Path traversal</a>',
                      '<link rel="stylesheet" href="https://elsewhere.invalid/f.css">',
                      '<script src="https://elsewhere.invalid/remote.js"></script>'):
            with self.subTest(value=value):
                self.put("index.html", "<html>"+value+"</html>")
                with self.assertRaises(pages.Failure):
                    self.publish()
        self.assertEqual(self.host.calls, [])

    def test_unknown_file_symlink_and_disguised_private_pdf(self):
        for path in ("assets/credentials.json", "assets/other.js", "assets/other.json", "other.pdf",
                     "site.tex", "assets/.env", ".gitignore"):
            with self.subTest(path=path):
                extra = self.put(path, "bad")
                with self.assertRaises(pages.Failure):
                    self.publish()
                extra.unlink()
        private = self.root / "revised-manuscript.pdf"
        private.write_bytes(small_pdf("Private manuscript"))
        (self.site / "about.html").unlink()
        (self.site / "about.html").symlink_to(private)
        with self.assertRaisesRegex(pages.Failure, "Symlink"):
            self.publish()
        (self.site / "about.html").unlink()
        self.put("about.html", "<html>Clean</html>")
        self.put(self.pdf, private.read_bytes())
        with self.assertRaisesRegex(pages.Failure, "Rebuild"):
            self.publish()
        self.assertEqual(self.host.calls, [])

    def test_mismatched_website_and_build(self):
        entries = pages.audit(self.site)
        self.put(self.sample, "<html>Different version</html>")
        with self.assertRaisesRegex(pages.Pending, "differ"):
            pages.check_public(self.sample, entries[self.sample], 1)
        self.host.page = {"source": pages.SOURCE}
        self.host.build = {"commit": "a"*40, "status": "built"}
        with self.assertRaisesRegex(pages.Pending, "new Pages"):
            pages.build_ready("b"*40, 5)
        self.host.build["status"] = "errored"
        with self.assertRaisesRegex(pages.Failure, "failed"):
            pages.build_ready("a"*40, 5)
        self.host.build["status"] = "built"
        pages.build_ready("a"*40, 5)

    def test_compressed_http_body(self):
        entries = pages.audit(self.site)
        data = (self.site/self.sample).read_bytes()
        stream = BytesIO(gzip.compress(data))
        stream.status, stream.url = 200, pages.BASE+"tag/MV0001/"
        stream.headers = {"Content-Encoding": "gzip"}
        with patch.object(self, "open", return_value=stream):
            pages.check_public(self.sample, entries[self.sample], 1)

    def test_invalid_rollout_stops_within_the_deadline(self):
        entries = pages.audit(self.site)
        self.put("index.html", "<html>Stale edition</html>")
        with patch.object(pages.time, "monotonic", side_effect=[0, 0, 0, 0, 0, 1, 1]), \
             patch.object(pages.time, "sleep") as sleep:
            with self.assertRaisesRegex(pages.Failure, "Timed out"):
                pages.verify(entries, 1)
            sleep.assert_called_once_with(1)


class CommandTests(unittest.TestCase):
    def test_gh_json_payload_and_hidden_errors(self):
        result = subprocess.CompletedProcess([], 0, b"{}", b"")
        failure = subprocess.CompletedProcess([], 1, b'{"status":"404"}', b"token should be secret")
        with patch.object(pages.subprocess, "run", side_effect=[result, failure, failure]) as cmd:
            payload = {"build_type": "legacy", "source": pages.SOURCE}
            pages.github(pages.PAGES, payload)
            args, kwargs = cmd.call_args
            self.assertIn("POST", args[0])
            self.assertEqual(json.loads(kwargs["input"]), payload)
            self.assertIsNone(pages.github(pages.PAGES, missing=True))
            with self.assertRaisesRegex(pages.Failure, "404") as caught:
                pages.github(pages.PAGES)
            self.assertNotIn("secret", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
