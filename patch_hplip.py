#!/usr/bin/env python3
from pathlib import Path
import sys

root = Path(sys.argv[1])
cups = root / "prnt" / "hpcups"

def patch(filename, old, new, already):
    path = cups / filename
    data = path.read_text()
    if old in data:
        data = data.replace(old, new)
        path.write_text(data)
        print(f"PATCH: {filename}")
    elif already(data):
        print(f"OK: {filename}")
    else:
        raise SystemExit(f"ERROR: no se reconoce el estado de {filename}")

for name in ("HPCupsFilter.cpp", "LJZjStream.cpp", "ModeJbig.cpp", "ModeJpeg.cpp"):
    patch(
        name,
        '#include "utils.h"',
        '#include "Utils.h"\n#include "../../common/utils.h"',
        lambda s: '#include "Utils.h"' in s and '#include "../../common/utils.h"' in s
    )

patch(
    "SystemServices.cpp",
    '#include "utils.h"',
    '#include "../../common/utils.h"',
    lambda s: '#include "../../common/utils.h"' in s
)

patch(
    "genJPEGStrips.cpp",
    "#include <malloc.h>",
    "#include <stdlib.h>",
    lambda s: "#include <stdlib.h>" in s
)

patch(
    "Pcl3Gui2.cpp",
    "m_run_ernie_filter = true;",
    "m_run_ernie_filter = false;",
    lambda s: "m_run_ernie_filter = false;" in s
)

print("Parche macOS aplicado y verificado.")
