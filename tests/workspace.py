"""One owned workspace per unittest class. Never sweep prior runs."""
import os
from pathlib import Path
import stat
import sys
import tempfile
import unittest


def is_reparse(info):
    return getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT


def checked_directory(path):
    info = path.lstat()
    if (not stat.S_ISDIR(info.st_mode) or is_reparse(info)
            or path.resolve(strict=True).parts != path.parts or not info.st_ino):
        raise RuntimeError(f"Unsafe fixture directory: {path}")
    return info


def recycle(root, identities):
    """Only release the original directory. Do not fall back to permanent deletion."""
    def verify_identity():
        for path, original in zip((root.parent, root), identities, strict=True):
            if not os.path.samestat(checked_directory(path), original):
                raise RuntimeError(f"Fixture directory replaced: {path}")

    def fail(error):
        raise error

    verify_identity()
    for directory, folders, files in root.walk(on_error=fail):
        for name in folders + files:
            entry = (directory / name).lstat()
            if (not (stat.S_ISREG(entry.st_mode) or stat.S_ISDIR(entry.st_mode))
                    or is_reparse(entry)):
                raise RuntimeError(f"Unexpected link or device: {directory / name}")

    try:
        from send2trash import send2trash
    except ModuleNotFoundError as exc:
        if exc.name != "send2trash":
            raise
        print(f"Fixtures retained (no Send2Trash): {root}", file=sys.stderr)
        return
    verify_identity()
    send2trash(str(root))
    try:
        root.lstat()
    except FileNotFoundError:
        return
    raise RuntimeError(f"Fixture directory still present: {root}")


class FixtureCase(unittest.TestCase):
    @classmethod
    def workspace(cls, base, prefix):
        parent = checked_directory(base)
        root = Path(tempfile.mkdtemp(prefix=prefix, dir=base))
        cls._clean = None
        cls.addClassCleanup(cls._finish, root, (parent, checked_directory(root)))
        return root

    def run(self, result=None):
        # Public unittest result only. An interrupted test must never inherit a prior pass.
        cls = type(self)
        previous = cls._clean
        cls._clean = False
        result = super().run(result)
        cls._clean = (previous is not False and result.wasSuccessful() and not result.shouldStop
                      and not result.skipped and not result.expectedFailures)
        return result

    @classmethod
    def _finish(cls, root, identities):
        if not cls._clean or os.environ.get("SWIFT_CYCLE_KEEP_FIXTURES"):
            print(f"Fixtures retained: {root}", file=sys.stderr)
            return
        recycle(root, identities)
