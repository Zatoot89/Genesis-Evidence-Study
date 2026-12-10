# Import full architecture assets into the public study

The exact recovered supplement is named Genesis_Architecture_Evidence_Supplement.zip. It has 64 indexed source files (including five complete native GLBs and 20 original render figures), one asset manifest and one README. SHA-256:

`888a1d40d8bede99e624a56b730eef090392135bcde2d2b9304ae959f4e285ea`

It is delivered separately in the research conversation because the connected repository interface cannot directly transfer its local binary file. The importer uses an exact ZIP digest and verifies every indexed member. It writes missing files only, preserves existing text conflicts and stops on conflicting binaries. It does not download anything, commit, or push by itself.

From a clean authenticated local clone, with Python 3.10+:

```sh
python scripts/import_architecture.py /path/to/Genesis_Architecture_Evidence_Supplement.zip
python scripts/import_architecture.py /path/to/Genesis_Architecture_Evidence_Supplement.zip --apply
git status --short
git add models/architecture figures/architecture evidence/architecture examples/architecture/azur ARCHITECTURE_SUPPLEMENT_README.md
git diff --cached --stat
git commit -m "Publish verified original architecture assets"
git push origin main
```

Review the conflict list; do not blindly overwrite existing reviewed records. Inspect full renders and ensure publication rights before the final commit. Once the files exist in Git, update the publication status and add direct full-size gallery links. The import script is not a GLB renderer or scene validator.

The exact package was tested on a fresh temporary directory: verify-only does not write, import writes 66 files, second pass finds 66 identical files, modified text is preserved, differing binary stops import, and an invalid archive is rejected (6/6 checks). This is local import rehearsal, not proof that the full package is already pushed.
