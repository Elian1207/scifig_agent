from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def test_compile():
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "src" / "compiler.py"),
            str(ROOT / "examples" / "lig_ag_lig_elements.json"),
            "-o",
            str(ROOT / "output" / "lig_ag_lig_elements.generated.jsx"),
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    out = ROOT / "output" / "lig_ag_lig_elements.generated.jsx"
    assert out.exists()
    text = out.read_text(encoding="ascii")
    assert "Generic elements renderer" in text
    assert "ag_bridge_group_1" in text
    assert "left_lig_pad" in text
    assert "try {" in text
    assert all(ord(ch) < 128 for ch in text)

if __name__ == "__main__":
    test_compile()
    print("[OK] test_compile passed.")
