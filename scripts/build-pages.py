"""Publish the same static notice at each of the original catalogue URLs."""

from pathlib import Path

root = Path(__file__).resolve().parents[1]
output = root / "dist"
paths = (root / "catalog-paths.txt").read_text().splitlines()
notice = (root / "index.html").read_bytes()

for route in ["", *paths]:
    directory = output / route
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "index.html").write_bytes(notice)

(output / "404.html").write_bytes(notice)
(output / ".nojekyll").touch()
