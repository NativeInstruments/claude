#!/usr/bin/env python3
"""Carries a Custom overlay over to a new Maschine version: a three-way merge per file.

  adapt.py <Built-in old> <Built-in new> <Custom old> <Custom new>
  e.g.     adapt.py ~/mplus/Built-in/3.7.3 ~/mplus/Built-in/3.7.4 ~/mplus/Custom/3.7.3 ~/mplus/Custom/3.7.4

For every file of <Custom old> (the base is the same path in <Built-in old>, "theirs" the one in <Built-in new>):

  unchanged      the built-in file did not change between the versions: copied as it is
  dropped        the overlay's file equals the old built-in one: not copied, the new built-in one applies
  merged         both changed, git merge-file merged them without conflicts: the merged file is written
  CONFLICT       both changed and overlap: written as <file>.conflict with conflict markers, and NOT as <file>,
                 so the new built-in file applies until it is resolved (push.sh does not push *.conflict)
  CHECK picture  a picture both changed: the overlay's is copied; check its size and frame count against the new one
  CHECK removed  the built-in file is gone in the new version: copied, but nothing may load it any more
  CHECK added    the overlay's own file (no built-in counterpart): copied; check its calls against the new scripts
  CHECK shadows  the overlay's own file, and the new version added a built-in one of that name, which it now
                 replaces: copied; decide whether to keep it
  CHECK no base  there is no <Built-in old> (no export of the old version): copied, compare with the new by hand

<Custom new> must not exist yet. Exit code 1 if any file needs a look (CONFLICT or CHECK), else 0.
"""
import filecmp, shutil, subprocess, sys
from pathlib import Path

TEXT = {".lua", ".txt"}


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    old_builtin, new_builtin, old_custom, new_custom = map(Path, sys.argv[1:])
    for folder in (new_builtin, old_custom):
        if not folder.is_dir():
            sys.exit(f"no such folder: {folder}")
    if new_custom.exists():
        sys.exit(f"{new_custom} exists already: remove it or choose another folder")
    have_base = old_builtin.is_dir()

    results = {}
    for source in sorted(p for p in old_custom.rglob("*") if p.is_file() and not p.name.startswith("._")):
        relative = source.relative_to(old_custom)
        base, theirs, target = old_builtin / relative, new_builtin / relative, new_custom / relative

        def copy(path=source, to=target):
            to.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, to)

        if not have_base:
            state = "CHECK no base"
            copy()
        elif not base.exists():
            state = "CHECK shadows" if theirs.exists() else "CHECK added"
            copy()
        elif not theirs.exists():
            state = "CHECK removed"
            copy()
        elif filecmp.cmp(base, theirs, shallow=False):
            state = "unchanged"
            copy()
        elif filecmp.cmp(source, base, shallow=False):
            state = "dropped"
        elif relative.suffix not in TEXT:
            state = "CHECK picture"
            copy()
        else:
            merged = subprocess.run(["git", "merge-file", "-p", "-L", "custom", "-L", "built-in old",
                                     "-L", "built-in new", str(source), str(base), str(theirs)],
                                    capture_output=True)
            if merged.returncode < 0 or merged.returncode > 127:
                sys.exit(f"git merge-file failed on {relative}: {merged.stderr.decode()}")
            if merged.returncode == 0:
                state = "merged"
                out = target
            else:
                state = "CONFLICT"
                out = target.with_name(target.name + ".conflict")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(merged.stdout)
        results.setdefault(state, []).append(str(relative))

    order = ["CONFLICT", "CHECK picture", "CHECK removed", "CHECK shadows", "CHECK added", "CHECK no base", "merged", "unchanged",
             "dropped"]
    for state in order:
        for name in results.get(state, []):
            print(f"{state:14} {name}")
    print("; ".join(f"{len(results[s])} {s}" for s in order if s in results) or "the overlay is empty")
    sys.exit(1 if any(s.startswith(("CONFLICT", "CHECK")) for s in results) else 0)


if __name__ == "__main__":
    main()
