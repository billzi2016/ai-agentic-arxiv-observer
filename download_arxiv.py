"""
Download the Cornell arXiv dataset from Kaggle.
Dataset: https://www.kaggle.com/datasets/Cornell-University/arxiv
Output:  data/arxiv-metadata-oai-snapshot.json  (~4 GB)
"""

import os
import sys
import zipfile
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = Path("data")
DATASET = "Cornell-University/arxiv"


def authenticate():
    token = os.getenv("KAGGLE_API_TOKEN")
    if not token:
        sys.exit("ERROR: KAGGLE_API_TOKEN not set in .env")

    # New-style token (KGAT_...) — set env var the kaggle package reads
    os.environ["KAGGLE_TOKEN"] = token

    # Also support legacy username+key style if someone switches later
    # os.environ["KAGGLE_USERNAME"] = ...
    # os.environ["KAGGLE_KEY"] = ...


def download():
    DATA_DIR.mkdir(exist_ok=True)

    try:
        import kaggle
    except ImportError:
        sys.exit("ERROR: kaggle package not installed. Run: pip install kaggle")

    kaggle.api.authenticate()

    print(f"Downloading dataset: {DATASET}")
    print(f"Destination: {DATA_DIR.resolve()}")
    print("This is ~4 GB — grab a coffee.\n")

    kaggle.api.dataset_download_files(
        DATASET,
        path=str(DATA_DIR),
        unzip=False,  # we unzip manually to show progress
        quiet=False,
    )

    # Find the downloaded zip
    zips = list(DATA_DIR.glob("*.zip"))
    if not zips:
        print("No zip file found — dataset may have been downloaded already or extracted directly.")
        return

    zip_path = zips[0]
    print(f"\nExtracting {zip_path.name} ...")

    with zipfile.ZipFile(zip_path, "r") as zf:
        members = zf.infolist()
        for i, member in enumerate(members, 1):
            print(f"  [{i}/{len(members)}] {member.filename}", end="\r")
            zf.extract(member, DATA_DIR)

    print(f"\nExtracted to {DATA_DIR.resolve()}")

    zip_path.unlink()
    print(f"Deleted zip: {zip_path.name}")

    # Show what we got
    print("\nFiles in data/:")
    for f in sorted(DATA_DIR.iterdir()):
        size_mb = f.stat().st_size / 1_048_576
        print(f"  {f.name:<50} {size_mb:>8.1f} MB")


if __name__ == "__main__":
    authenticate()
    download()
