"""The demo has to print exactly what the documents and the animation quote."""

import subprocess
import sys
from pathlib import Path


def test_the_demo_prints_what_the_documents_quote():
    here = Path(__file__).parent
    done = subprocess.run([sys.executable, "demo.py"], cwd=here, capture_output=True, text=True, check=True)
    assert done.stdout == (here / "expected-output.txt").read_text()
