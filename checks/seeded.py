"""The planted findings and decoys of the Lumen Tea Co. Google account, read from hunt/seeded.pack.

The pack is base64 of zlib-compressed JSON (a courtesy against casual spoilers, not security). The labs 10 and 11 and
the final checkpoint (lab 12) score against it.
"""

import base64
import json
import zlib
from functools import lru_cache

from .lib import ROOT


@lru_cache(maxsize=1)
def seeded():
    raw = (ROOT / "hunt" / "seeded.pack").read_bytes().strip()
    return json.loads(zlib.decompress(base64.b64decode(raw)).decode("utf-8"))
