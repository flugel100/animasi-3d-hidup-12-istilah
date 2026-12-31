#!/usr/bin/env python3
"""Tes validator: repo asli lulus, mutasi cacat harus gagal."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = ROOT / "scripts" / "cek-struktur.py"


def jalan(root):
    return subprocess.run(
        [sys.executable, str(VALIDATOR), str(root)],
        capture_output=True, text=True).returncode


def salin(tmp):
    tujuan = Path(tmp) / "repo"
    shutil.copytree(ROOT, tujuan,
                    ignore=shutil.ignore_patterns(".git"))
    return tujuan


def main():
    assert jalan(ROOT) == 0, "repo asli harus lulus"
    with tempfile.TemporaryDirectory() as tmp:
        repo = salin(tmp)
        readme = repo / "README.md"
        teks = readme.read_text()
        teks = __import__("re").sub(
            r"Versi saat ini: \*\*[0-9.]+\*\*",
            "Versi saat ini: **9.9.9**", teks)
        readme.write_text(teks)
        assert jalan(repo) != 0, "versi tidak sinkron harus gagal"
    with tempfile.TemporaryDirectory() as tmp:
        repo = salin(tmp)
        skill = repo / "SKILL.md"
        skill.write_text(skill.read_text() + "\nTO" + "DO perbaiki\n")
        assert jalan(repo) != 0, "placeholder harus gagal"
    with tempfile.TemporaryDirectory() as tmp:
        repo = salin(tmp)
        (repo / "docs" / "checklist-preview.md").unlink()
        assert jalan(repo) != 0, "file wajib hilang harus gagal"
    with tempfile.TemporaryDirectory() as tmp:
        repo = salin(tmp)
        (repo / "catatan.txt").write_text(
            "hubungi seseorang" + "@" + "contoh.id\n")
        assert jalan(repo) != 0, "email di txt harus gagal"
    with tempfile.TemporaryDirectory() as tmp:
        repo = salin(tmp)
        skill = repo / "SKILL.md"
        baris = [b for b in skill.read_text().splitlines()
                 if not b.startswith("| 12 |")]
        skill.write_text("\n".join(baris) + "\n")
        assert jalan(repo) != 0, "tabel 11 istilah harus gagal"
    print("OK: 6 tes validator lulus")
    return 0


if __name__ == "__main__":
    sys.exit(main())
