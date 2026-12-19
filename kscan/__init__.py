"""kscan package.

The internal modules were written as a flat tree and import each other by
bare names (``from config import get_config``).  Rather than rewriting 137
files, the package directory is added to ``sys.path`` here so those imports
keep working inside a wheel install.

Author: Selim Keskin
"""

import sys
from pathlib import Path

_HERE = str(Path(__file__).resolve().parent)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

__version__ = "2.0.0"
