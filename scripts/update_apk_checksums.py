#!/usr/bin/env python3

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APK_DIR = ROOT / "dl"
README = ROOT / "README.md"
RAW_BASE = "https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl"

APPS = {
    "fieldcam.apk": ("FieldCam: GPS Camera", "https://www.narzary.com/products/fieldcam", "Captures photos and videos with GPS coordinates, address, date, time, and a map preview."),
    "fluidclean.apk": ("FluidClean: Clean your device", "https://www.narzary.com/products/fluidclean", "Cleans device storage and provides tools for easy device maintenance and control."),
    "inbrief.apk": ("InBrief", "https://inbrief.news", "Concise, curated news summaries with category feeds, search, bookmarking, and dark mode."),
    "kidzdraw.apk": ("Kidz Learn & Draw", "https://www.narzary.com/products/kids-draw", "Tracing, shape drawing, coloring, and learning games with offline parent progress tracking."),
    "petpal.apk": ("PetPal Assistant", "https://www.narzary.com/products/petpal", "An animated virtual pet that floats over apps with task rewards, motivational quotes, voice interaction, and wellness reminders."),
    "quotecraft.apk": ("QuoteCraft: Quotes & Stories", "https://www.narzary.com/products/quotecraft", "Creates quote graphics, posters, and animated multi-screen video stories with photo, canvas, and music tools."),
    "scanflow.apk": ("Narzary Scan: Doc, ID Card & Book Scanner", "https://www.narzary.com/products/scanflow", "Document capture, edge cleanup, on-device OCR, PDF viewing, and protected scan storage."),
    "trueseal.apk": ("TrueSeal: Sign and Verify Documents", "https://www.narzary.com/products/trueseal", "Signs and verifies documents with cryptographic techniques to establish authenticity and integrity."),
    "uniview.apk": ("UniView: Universal document viewer", "https://www.narzary.com/products/uniview", "Opens and manages documents in a universal, easy-to-use Android viewer."),
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    apks = sorted(APK_DIR.glob("*.apk"), key=lambda path: path.name)
    if not apks:
        raise SystemExit("No APK files found in dl/")

    rows = []
    for apk in apks:
        if apk.name in APPS:
            title, product_url, description = APPS[apk.name]
        else:
            title = apk.stem.replace("-", " ").replace("_", " ").title()
            product_url = ""
            description = "Android application package."

        download_url = f"{RAW_BASE}/{apk.name}"
        title_cell = f"[{title}]({product_url})" if product_url else title
        rows.append(
            f"| {title_cell} | {description} | "
            f"[{apk.name}]({download_url}) | `{sha256(apk)}` |"
        )

    text = README.read_text()
    marker = "## Checksum Verification"
    table_start = text.find("| Application | Description | Direct download | SHA-256 checksum |")
    if table_start == -1:
        raise SystemExit("Applications table not found in README.md")

    section_end = text.find(marker, table_start)
    if section_end == -1:
        raise SystemExit("Checksum Verification section not found in README.md")

    table_end = text.rfind("\n", table_start, section_end)
    table_text = "\n".join([
        "| Application | Description | Direct download | SHA-256 checksum |",
        "|---|---|---|---|",
        *rows,
        "",
    ])
    text = text[:table_start] + table_text + text[section_end:]
    README.write_text(text)

    print(f"Updated README.md with {len(rows)} APKs")


if __name__ == "__main__":
    main()
