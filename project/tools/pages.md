# Publishing the web edition

The public destination is [Morphisms of Varieties](https://suanimath.github.io/morphisms-of-varieties/).
The [repository](https://github.com/Suanimath/morphisms-of-varieties) serves the reader at its root
and keeps the complete source project under [`project/`](https://github.com/Suanimath/morphisms-of-varieties/tree/main/project).
Existing links to tagged results and the two books retain their original paths.

## What gets published

| Repository path | Contents |
| --- | --- |
| `tag/`, `assets/`, `pdf/` and the root pages | The generated website, with local fonts, formulae and search |
| `project/monograph/`, `project/theory/` and `project/research/` | Book sources, generated chapters, computations, research notes and the early sample |
| `project/web/` and `project/tools/` | Site generator, tag registry, assets, tests and release tools |
| `project/output/` | Five PDFs, three source archives, the offline web ZIP, the Chinese reading guide and output checksums |
| `project/FILES.sha256` | SHA-256 of every published file except the list itself, with paths relative to the repository root |

The optional `--include-originals` switch adds the two original PDFs at the top level of `project/`,
the working papers in `project/theory/notes/` and the independent draft in
`project/theory/general/schoen.tex`. Use it only with permission to distribute that material.
The early research programme in `project/research/` belongs to the standard edition.
Neither mode copies local Git metadata, temporary build directories, credentials or private
conversations. The already published site is not duplicated inside `project/output/site/`.

To verify a downloaded repository in its root directory, run the following command.

```sh
sha256sum --check --strict --quiet project/FILES.sha256
```

From a fresh clone, change into `project/` before running the build commands below.

## Check the edition offline

Run these commands at the source project root. They need Python 3.10 or newer, Git, Poppler's
`pdfinfo`, `pdftotext` and `pdfdetach`, and the project's book and website build dependencies.
The tests and release audit work without a GitHub account.

```sh
python3 -B tools/test_pages.py -v
python3 -B tools/edition.py --build --verify
python3 -B web/build.py --zip
python3 -B tools/edition.py --pack
python3 -B web/build.py --check
python3 -B tools/pages.py --dry-run --include-originals --site output/site
```

The tests use a temporary local Git repository, simulated REST responses and in-memory HTTP responses.
The web checker verifies the tag graph, anchors, math annotations and search index. The release
checker audits the generated website, compares both books with the public PDFs in `output/pdf/`,
and reads all archive members without extracting them. It rejects unsafe paths, unexpected file
types, outdated source files and mismatched package checksums. The offline web ZIP must contain
the same bytes as the generated reader. Add `--list-files` to print all paths and hashes.
The tool's temporary files live under `tmp/revision/pages-helper/`.

During editing, use `python3 -B tools/pages.py --dry-run --site-only --site tmp/web/preview`
for a reader-only check. Draft builds may take their PDFs from `tmp/pdfs/`. A newer draft can
therefore fail the comparison with the previous public edition. The read-only `--site-only` switch
also works with `--verify-live`. Publication always includes the source project.

Use the final `output/site/` for publication. Quote a custom site path in the shell if it contains
spaces. The publisher passes paths to Git as separate arguments. The commands in this guide include
the manuscript supplement. Omit `--include-originals` consistently for a standard release.

Review the site in a browser before publication. Check a mathematical formula, an exercise, a proof,
a reference and a search result. In the PDF editions, inspect the title pages and bibliography.
The release checks detect many mistakes, but they cannot certify authorship or publication rights.

## Publish an approved edition

Use the [GitHub CLI](https://cli.github.com/manual/gh_api) signed in as the repository owner.
The account needs permission to push to the public repository and administer Pages.
The CLI uses its normal authentication settings, including `GH_CONFIG_DIR` if set.
Keep tokens out of arguments, URLs and site files. The publisher uses the project title and
the account's [GitHub-provided no-reply address](https://docs.github.com/en/account-and-profile/reference/email-addresses-reference)
for public Git metadata.

```sh
python3 -B tools/pages.py --publish --include-originals --site output/site --timeout 900
```

1. The publisher audits the files again and stages the exact bytes in a fresh temporary repository.
   It checks the public checksum list and compares every Git tree entry with the approved path,
   file mode and blob identifier. The working project's Git index, remotes and local branches stay untouched.
2. It checks the account, repository, branch and any existing Pages configuration.
   An unset default branch is accepted only on a first publication with no Git references and no
   Pages site. Later editions must follow the linear history created by this tool on `main`.
   Commit markers bind each published tree to its parent. They detect accidental manual edits and do
   not serve as cryptographic signatures.
3. It sends a normal fast-forward update to `main`. An identical edition skips the push.
   Removing a published HTML or PDF path, encountering an unfamiliar commit, or finding an unexpected
   Pages source stops the update. There is no force push.
4. On first publication it creates the [Pages configuration](https://docs.github.com/en/rest/pages/pages)
   using `POST /repos/Suanimath/morphisms-of-varieties/pages` with branch `main`, path `/` and
   build type `legacy`. The root [`.nojekyll` file](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)
   allows GitHub to serve the generated files directly. This project supplies no workflow file.
5. The publisher checks the latest build against the release commit when the build endpoint is available.
   If that endpoint returns 404, the site status must be `built`. It compares public HTTP responses with
   the audited files and checks that the repository remains public, that `main` is the default branch,
   and that the [current main branch](https://docs.github.com/en/rest/git/refs#get-a-reference)
   still points to the expected commit.

## Verify a deployment independently

```sh
python3 -B tools/pages.py --verify-live --include-originals --site output/site --timeout 900
```

This read-only command needs no GitHub credentials. It audits the local edition first, then fetches
the homepage, contents, search, downloads, bibliography, three sample tag URLs, both stylesheets,
the reader and search scripts, representative fonts and both books. It also samples the project
file list, source text, Chinese guide, ZIP archives and any included original PDFs. It requires a
direct HTTP 200 response and an exact SHA-256 match for each sample.
The local audit checks document paths referenced from HTML and CSS. It does not test external citations,
every anchor, or JavaScript behavior.

For an independent check in an authenticated terminal, compare the commit printed at publication with
the first and third results below. The second result should report `main`, `/` and `legacy`.

```sh
gh api --hostname github.com repos/Suanimath/morphisms-of-varieties/git/ref/heads/main --jq '.object.sha'
gh api --hostname github.com repos/Suanimath/morphisms-of-varieties/pages --jq '[.source.branch,.source.path,.build_type,.status,.html_url]'
gh api --hostname github.com repos/Suanimath/morphisms-of-varieties/pages/builds/latest --jq '[.commit,.status]'
```

The timeout applies to rollout checks, in seconds. If the deployment is still propagating, repeat
`--verify-live` against the same release directory. If the push succeeded but Pages setup failed,
inspect [the publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
and rerun `--publish` with the same approved files. A changed remote history requires review.
Do not reset the public branch to resolve a failed check.

## Release boundaries and size

The path lists in `pages.py` and `project_files.py` separate the reader from the source edition.
The publisher rejects links to local files, symlinks, unknown paths, common credential patterns
and unresolved KaTeX font URLs. It checks PDF metadata, extracted text, URLs and attachments.
The two reader PDFs must match their checked editions in `output/pdf/` byte for byte. A source file
may mention a manuscript filename in a validation rule. Such references never select a PDF for release.

Keep individual files within [GitHub's 100 MiB Git limit](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).
The tool stages the whole directory through Git and checks every path in the index. It sends a single
Git update, regardless of the number of tag pages. The [repository limits](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits)
include a 2 GB cap per push and a recommendation to keep each directory within 3,000 entries.
The release report shows the number of tag directories and the size of the largest file.
The audit caps the published tree at one billion bytes. [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
also include a ten-minute deployment timeout and soft limits of 100 GB of monthly bandwidth and
ten branch builds per hour. Bundle editorial changes into one publication. Monitor repository growth
as revised PDF editions accumulate in Git history.
