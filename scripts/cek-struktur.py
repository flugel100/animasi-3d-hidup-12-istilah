#!/usr/bin/env python3
"""Validator repo skill animasi-3d-hidup-12-istilah.

Memeriksa frontmatter, sinkronisasi versi, tautan lokal, kehadiran
12 istilah, dan larangan placeholder serta data personal.
Keluar 0 bila lulus, 1 bila ada temuan.
"""
import re
import sys
from pathlib import Path

WAJIB = [
    "README.md", "SKILL.md", "CHANGELOG.md", "LICENSE",
    "CONTRIBUTING.md", "AGENTS.md", ".gitignore",
    "docs/checklist-preview.md", "docs/template-brief.md",
    "examples/brief-jantung.md", "examples/brief-karakter-hutan.md",
    "scripts/cek-struktur.py", "scripts/tes-cek-struktur.py",
    ".github/workflows/ci.yml",
]
ISTILAH = [
    "displacement mapping", "fractal branching",
    "procedural textures", "soft shadows", "ambient occlusion",
    "subsurface scattering", "planar reflection", "flow map",
    "particle system", "volumetric light", "emissive", "bloom",
]
LARANGAN = [
    (r"\bTO" + r"DO\b|\bTB" + r"D\b|lorem ip" + r"sum",
     "placeholder"),
    (r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}",
     "token GitHub"),
    (r"sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}"
     r"|AIza[0-9A-Za-z_-]{20,}", "kunci API"),
    (r"Bearer\s+[A-Za-z0-9._-]{16,}", "header Bearer"),
    (r"BEGIN [A-Z ]*PRIVATE KEY", "private key"),
    (r"[\w.+-]+@[\w-]+\.[\w.-]+", "alamat email"),
    (r"/ho" + r"me/[a-z]+/|/Us" + r"ers/[^/\s]+/", "path lokal"),
    (r"drive\.goo" + r"gle\.com", "tautan Drive"),
]
EKSTENSI_BINER = {".png", ".jpg", ".jpeg", ".gif", ".mp4", ".zip",
                  ".pdf", ".woff", ".woff2", ".ico"}


def baca(root, rel):
    return (root / rel).read_text(encoding="utf-8")


def cek(root):
    masalah = []
    for rel in WAJIB:
        if not (root / rel).is_file():
            masalah.append(f"file wajib hilang: {rel}")
    if masalah:
        return masalah

    skill = baca(root, "SKILL.md")
    readme = baca(root, "README.md")
    changelog = baca(root, "CHANGELOG.md")
    agents = baca(root, "AGENTS.md")

    m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    if not m:
        masalah.append("SKILL.md tanpa frontmatter")
        versi = None
    else:
        fm = m.group(1)
        if not re.search(r"^name:\s*animasi-3d-hidup-12-istilah\s*$",
                         fm, re.M):
            masalah.append("frontmatter name tidak cocok")
        vm = re.search(r"^version:\s*(\d+\.\d+\.\d+)\s*$", fm, re.M)
        versi = vm.group(1) if vm else None
        if not versi:
            masalah.append("frontmatter version hilang")
        if not re.search(r"^description:\s*\S", fm, re.M):
            masalah.append("frontmatter description hilang")
        for baris in fm.splitlines():
            if "\t" in baris or not re.match(
                    r"^[a-z_-]+:\s+\S.*$", baris):
                masalah.append(f"frontmatter rusak: {baris!r}")

    if versi:
        if f"version-{versi}-" not in readme:
            masalah.append("badge versi README tidak sinkron")
        if f"Versi saat ini: **{versi}**" not in readme:
            masalah.append("baris versi README tidak sinkron")
        if f"## [{versi}]" not in changelog:
            masalah.append("CHANGELOG versi tidak sinkron")
        if not re.search(rf"^# AGENTS\.md .* {re.escape(versi)}$",
                         agents, re.M):
            masalah.append("AGENTS.md versi tidak sinkron")

    gabungan = (skill + readme).lower()
    for nama, teks in [("SKILL.md", skill), ("README.md", readme)]:
        baris = re.findall(r"^\|\s*(\d+)\s*\|\s*([^|]+)\|",
                           teks, re.M)
        nomor = [int(n) for n, _ in baris]
        if nomor != list(range(1, 13)):
            masalah.append(
                f"tabel istilah {nama} tidak tepat 12 berurutan")
        else:
            for (_, sel), istilah in zip(baris, ISTILAH):
                if istilah not in sel.strip().lower():
                    masalah.append(
                        f"baris tabel {nama} salah: {sel.strip()}")
    for frasa in ["rapi dulu", "topik narasi bebas", "tepat 12",
                  "kritikus buta", "delta visual"]:
        if frasa not in gabungan:
            masalah.append(f"frasa wajib hilang: {frasa}")

    lisensi = baca(root, "LICENSE")
    m_nama = re.search(r"Copyright \(c\) \d+ (.+)", lisensi)
    nama_pemilik = m_nama.group(1).strip() if m_nama else ""
    m_owner = re.search(r"github\.com/([A-Za-z0-9-]+)/", readme)
    owner = m_owner.group(1) if m_owner else ""
    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() in EKSTENSI_BINER:
            continue
        teks = path.read_text(encoding="utf-8", errors="ignore")
        rel = path.relative_to(root).as_posix()
        for pola, label in LARANGAN:
            if re.search(pola, teks, re.I):
                masalah.append(f"{label} ditemukan di {rel}")
        if rel != "LICENSE" and nama_pemilik and re.search(
                re.escape(nama_pemilik), teks, re.I):
            masalah.append(f"nama personal ditemukan di {rel}")
        if rel != "README.md" and owner and re.search(
                re.escape(owner), teks, re.I):
            masalah.append(f"handle personal ditemukan di {rel}")

    checklist = baca(root, "docs/checklist-preview.md")
    if len(checklist) < 500 or "kritikus buta" not in checklist.lower():
        masalah.append("checklist preview kosong atau tidak lengkap")
    template = baca(root, "docs/template-brief.md")
    for field in ["Nyata vs pendekatan", "delta visual"]:
        if field not in template:
            masalah.append(f"template brief kehilangan field: {field}")

    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        teks = path.read_text(encoding="utf-8")
        target_list = re.findall(r"\]\(([^)]+)\)", teks)
        target_list += re.findall(r"^\[[^\]]+\]:\s*(\S+)",
                                  teks, re.M)
        target_list += re.findall(r'href="([^"]+)"', teks)
        for target in target_list:
            if target.startswith(("http://", "https://", "#",
                                  "mailto:")):
                continue
            bersih = target.split("#")[0]
            if bersih and not (path.parent / bersih).exists():
                masalah.append(
                    f"tautan lokal rusak di "
                    f"{path.relative_to(root)}: {target}")
    return masalah


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    masalah = cek(root)
    if masalah:
        for item in masalah:
            print(f"GAGAL: {item}")
        return 1
    print("OK: struktur repo lulus validasi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
