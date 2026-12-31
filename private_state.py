"""Private gateway state shared by the CLI, listeners and bridges."""
from contextlib import contextmanager
import os
from pathlib import Path
import secrets

import host_os


def directory(path, *, create=False):
    """Reject links anywhere on the way, including above a new directory."""
    path = Path(path).absolute()
    existing = path
    if create:
        while not os.path.lexists(existing) and existing.parent != existing:
            existing = existing.parent
    if ".." in path.parts or not host_os.plain(existing):
        raise host_os.NotPrivate(f"Use a path without links or parent references for {path}.")
    if not create:
        path.lstat()
    host_os.private_directory(path)


@contextmanager
def staged(path, data, *, prefix=".stage-", suffix=".tmp"):
    """Flush and close before renaming. The caller can recheck its inputs before publication."""
    path = Path(path)
    directory(path.parent)
    staged_path = path.with_name(prefix + secrets.token_hex(16) + suffix)
    fd = host_os.create_private(staged_path)
    try:
        with os.fdopen(fd, "wb") as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        yield staged_path
        host_os.sync_folder(path.parent)
    finally:
        staged_path.unlink(missing_ok=True)


def replace(path, data):
    with staged(path, data) as temp:
        if os.path.lexists(path):
            host_os.check_private(path)
        host_os.replace_file(temp, path)
