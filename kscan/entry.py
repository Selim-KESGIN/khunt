"""Console-script entry: resolve the data home, then run the CLI.

The internal code uses relative ``./data/`` paths.  Running the installed
console script from an arbitrary project directory would scatter index/cache
files into that project, so the working directory is pinned here:

1. ``KSCAN_DATA``            — explicit override (wins over everything)
2. source/editable checkout  — the tool home (parent of the package)
3. wheel install             — ``$XDG_DATA_HOME/kscan`` or ``~/.local/share/kscan``
"""

import os
from pathlib import Path


def _data_home() -> Path:
    """Resolve and create the data directory (see module docstring)."""
    env = os.environ.get("KSCAN_DATA")
    if env:
        path = Path(env).expanduser()
    else:
        here = Path(__file__).resolve().parent
        if "site-packages" in str(here) or "dist-packages" in str(here):
            base = Path(
                os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share")
            )
            path = base / "kscan"
        else:
            path = here.parent
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> int:
    """Pin the working directory to the data home and run the CLI."""
    os.chdir(_data_home())
    from cli import main as _cli_main

    return _cli_main()
