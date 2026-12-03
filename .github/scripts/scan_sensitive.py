#!/usr/bin/env python3
"""Fail if the tree contains disallowed identifiers or firmware images.

Detects:
  * IPv4 addresses outside IANA documentation ranges
  * MAC addresses
  * Common public-tunnel URL hosts
  * Private-key block headers
  * Firmware / disk-image file extensions

Allowed IPv4 examples are limited to TEST-NET ranges (RFC 5737):
192.0.2.0/24, 198.51.100.0/24, and 203.0.113.0/24.
Use placeholders such as <DEVICE_IP> instead of live addresses.
"""

from __future__ import annotations

import ipaddress
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

SKIP_DIR_NAMES = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
}

# IANA documentation (TEST-NET) ranges from RFC 5737.
DOC_NETWORKS = (
    ipaddress.ip_network("192.0.2.0/24"),
    ipaddress.ip_network("198.51.100.0/24"),
    ipaddress.ip_network("203.0.113.0/24"),
)

IPV4_RE = re.compile(
    r"\b(?:(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}"
    r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\b"
)
MAC_RE = re.compile(r"\b(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}\b")
# Constructed so this source file does not itself contain a key header.
PRIVATE_KEY_RE = re.compile(
    r"-----BEGIN(?: [A-Z0-9]+)* PRIVATE KEY-----"
)
TUNNEL_RE = re.compile(
    r"(?i)\b(?:[a-z0-9-]+\.)*(?:"
    r"ngrok\.io|ngrok-free\.app|ngrok-free\.dev|ngrok\.app|"
    r"trycloudflare\.com|cfargotunnel\.com|"
    r"loca\.lt|localtunnel\.me|"
    r"serveo\.net|localhost\.run|"
    r"bore\.pub|pagekite\.me|"
    r"tunnelmole\.com|telebit\.io"
    r")\b"
)

FIRMWARE_EXTENSIONS = {
    ".bin",
    ".img",
    ".fw",
    ".ubi",
    ".ubifs",
    ".squashfs",
    ".jffs2",
    ".yaffs",
    ".yaffs2",
    ".ota",
    ".fastboot",
    ".sparseimage",
    ".ext4",
    ".ext3",
    ".ext2",
    ".iso",
    ".wic",
    ".rfs",
    ".rootfs",
}

TEXT_SUFFIXES = {
    "",
    ".md",
    ".txt",
    ".yml",
    ".yaml",
    ".toml",
    ".py",
    ".sh",
    ".bash",
    ".cfg",
    ".ini",
    ".json",
    ".csv",
    ".tsv",
    ".xml",
    ".html",
    ".rst",
    ".gitignore",
    ".gitattributes",
    ".in",
    ".example",
    ".license",
}

# Special filenames without a meaningful suffix.
TEXT_NAMES = {
    "LICENSE",
    "Makefile",
    "Dockerfile",
    ".gitignore",
    ".gitleaks.toml",
    ".pre-commit-config.yaml",
    ".editorconfig",
}


def is_doc_ipv4(text: str) -> bool:
    try:
        addr = ipaddress.IPv4Address(text)
    except ipaddress.AddressValueError:
        return False
    return any(addr in network for network in DOC_NETWORKS)


def iter_repo_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIR_NAMES for part in path.parts):
            continue
        yield path


def is_probably_text(path: Path) -> bool:
    if path.name in TEXT_NAMES:
        return True
    suffix = path.suffix.lower()
    if suffix in TEXT_SUFFIXES or path.name.startswith("."):
        return True
    # Treat suffix-less files as text if they decode.
    if suffix == "":
        return True
    return suffix in {".md", ".yml", ".yaml", ".toml", ".py"}


def scan_file(path: Path, findings: list[str]) -> None:
    rel = path.relative_to(ROOT)
    if path.suffix.lower() in FIRMWARE_EXTENSIONS or "".join(path.suffixes).lower() in FIRMWARE_EXTENSIONS:
        findings.append(f"{rel}: firmware or disk-image extension is not allowed")
        return
    # Multi-suffix names like firmware.ext4.img already caught by last suffix.

    if not is_probably_text(path):
        return

    try:
        data = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return

    for lineno, line in enumerate(data.splitlines(), 1):
        for match in IPV4_RE.finditer(line):
            value = match.group(0)
            if not is_doc_ipv4(value):
                findings.append(
                    f"{rel}:{lineno}: IPv4 address outside documentation ranges"
                )
        if MAC_RE.search(line):
            findings.append(f"{rel}:{lineno}: MAC address")
        if TUNNEL_RE.search(line):
            findings.append(f"{rel}:{lineno}: public tunnel URL host")
        if PRIVATE_KEY_RE.search(line):
            findings.append(f"{rel}:{lineno}: private-key block header")


def main() -> int:
    if not ROOT.exists():
        print(f"Repository root not found: {ROOT}", file=sys.stderr)
        return 2

    findings: list[str] = []
    for path in sorted(iter_repo_files(ROOT)):
        scan_file(path, findings)

    if findings:
        print("Disallowed content found:", file=sys.stderr)
        for item in findings:
            print(f"  {item}", file=sys.stderr)
        print(
            "Replace live identifiers with placeholders such as <DEVICE_IP>, "
            "use RFC 5737 documentation addresses for examples, and do not "
            "commit firmware images.",
            file=sys.stderr,
        )
        return 1

    print("Pattern scan passed: no disallowed identifiers or firmware images.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
