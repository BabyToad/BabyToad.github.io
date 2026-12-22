"""Generate committed responsive images. See scripts/README.md for usage."""

import argparse
import hashlib
import json
import re
from pathlib import Path

from PIL import Image, ImageOps, __version__, features

ROOT = Path(__file__).resolve().parents[1]
IMAGE_ROOT = ROOT / "assets/images"
MANIFEST = ROOT / "_data/images.json"
SETTINGS = {"widths": [480, 960], "webp_quality": 82, "avif_quality": 55,
            "webp_method": 6, "avif_speed": 6}
GENERATED = re.compile(r"-\d+w\.(webp|avif)$", re.I)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def url(path):
    return "/" + path.relative_to(ROOT).as_posix()


def originals():
    return sorted(p for p in IMAGE_ROOT.rglob("*")
                  if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
                  and not GENERATED.search(p.name))


def current(source, entry, outputs):
    """Reuse only an intact set. A corrupt or missing sibling rebuilds this original."""
    if not entry or entry.get("sha256") != digest(source):
        return False
    width, height = entry.get("width"), entry.get("height")
    if not width or not height:
        return False
    widths = sorted({min(w, width) for w in SETTINGS["widths"]})
    targets = set()
    for codec in ("webp", "avif"):
        variants = entry.get(codec, [])
        if len(variants) != len(widths):
            return False
        for w, item in zip(widths, variants):
            target = source.with_name(f"{source.stem}-{w}w.{codec}")
            h = max(1, round(height * w / width))
            if (item.get("src") != url(target) or item.get("width") != w or
                    item.get("height") != h or not target.is_file() or
                    not 0 < target.stat().st_size == item.get("bytes") <= 500_000 or
                    digest(target) != item.get("sha256")):
                return False
            targets.add(target)
    if targets & outputs or source in targets:
        raise SystemExit(f"Conflicting image stems: {source}")
    outputs.update(targets)
    return True


def generate():
    for codec in ("webp", "avif"):
        if not features.check(codec):
            raise SystemExit(f"Pillow needs {codec} support; see scripts/README.md")
    previous = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    cached = previous.get("images", {}) if previous.get("settings") == SETTINGS else {}
    default_version = previous.get("pillow", __version__) if cached else __version__
    images = {}
    outputs = set()
    reused = 0
    for source in originals():
        key = url(source)
        if current(source, cached.get(key), outputs):
            images[key] = cached[key]
            reused += 1
            continue
        with Image.open(source) as raw:
            if getattr(raw, "is_animated", False):
                print(f"Skip animation (keep original): {url(source)}")
                continue
            image = ImageOps.exif_transpose(raw).convert("RGBA")
            if image.getextrema()[3] == (255, 255):
                image = image.convert("RGB")
            entry = {"width": image.width, "height": image.height,
                     "sha256": digest(source), "webp": [], "avif": []}
            for width in sorted({min(w, image.width) for w in SETTINGS["widths"]}):
                height = max(1, round(image.height * width / image.width))
                resized = image.resize((width, height), Image.Resampling.LANCZOS)
                for codec in ("webp", "avif"):
                    target = source.with_name(f"{source.stem}-{width}w.{codec}")
                    if target in outputs or target == source:
                        raise SystemExit(f"Conflicting image stems: {source}")
                    outputs.add(target)
                    options = {"quality": SETTINGS[f"{codec}_quality"]}
                    if codec == "webp":
                        options["method"] = SETTINGS["webp_method"]
                    else:
                        options.update(speed=SETTINGS["avif_speed"], max_threads=1)
                    resized.save(target, format=codec.upper(), **options)
                    size = target.stat().st_size
                    if size > 500_000:
                        raise SystemExit(f"Derivative exceeds 500 KB: {target}")
                    entry[codec].append({"src": url(target), "width": width,
                                         "height": height, "bytes": size,
                                         "sha256": digest(target)})
            if __version__ != default_version:
                entry["pillow"] = __version__
            images[key] = entry
            print(f"Generated {url(source)}")
    # Only remove derivatives with our reserved suffix, inside assets/images.
    for old in IMAGE_ROOT.rglob("*"):
        if GENERATED.search(old.name) and old not in outputs:
            old.unlink()
    result = {"settings": SETTINGS, "pillow": default_version, "images": images}
    if result != previous:
        MANIFEST.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Reused {reused} of {len(images)} originals")


def check():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert data["settings"] == SETTINGS, "Encoder settings changed; regenerate"
    expected = set()
    for source in originals():
        with Image.open(source) as image:
            if getattr(image, "is_animated", False):
                continue
            oriented = ImageOps.exif_transpose(image)
            dimensions = oriented.size
        key = url(source)
        expected.add(key)
        entry = data["images"][key]
        assert entry["sha256"] == digest(source), f"Changed original: {key}"
        assert dimensions == (entry["width"], entry["height"]), key
        widths = sorted({min(w, dimensions[0]) for w in SETTINGS["widths"]})
        for codec in ("webp", "avif"):
            assert [v["width"] for v in entry[codec]] == widths, key
            for variant in entry[codec]:
                path = ROOT / variant["src"].lstrip("/")
                assert path.stat().st_size == variant["bytes"] <= 500_000, path
                assert digest(path) == variant["sha256"], path
                with Image.open(path) as image:
                    image.load()
                    assert image.size == (variant["width"], variant["height"]), path
    assert set(data["images"]) == expected, "Removed originals; regenerate"
    listed = {v["src"] for entry in data["images"].values()
              for codec in ("webp", "avif") for v in entry[codec]}
    actual = {url(p) for p in IMAGE_ROOT.rglob("*") if GENERATED.search(p.name)}
    assert actual == listed, "Stale derivatives; regenerate"
    print(f"Verified {len(expected)} originals and {len(listed)} derivatives")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without writing")
    args = parser.parse_args()
    if args.check:
        check()
    else:
        generate()
