#!/usr/bin/env python3
import argparse
import os
import random
from pathlib import Path

from datasets import load_dataset


def main():
    parser = argparse.ArgumentParser(
        description="Download 20 random images from zh-plus/tiny-imagenet into an output directory."
    )
    parser.add_argument("-o", "--outdir", required=True, help="Output directory")
    parser.add_argument("-n", "--num", type=int, default=20, help="Number of images to save (default: 20)")
    parser.add_argument("--split", default="train", choices=["train", "valid", "test"], help="Dataset split to sample from")
    parser.add_argument("--seed", type=int, default=None, help="Random seed for reproducible sampling")
    args = parser.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    ds = load_dataset("zh-plus/tiny-imagenet", split=args.split)

    if args.num > len(ds):
        raise ValueError(f"Requested {args.num} images, but split '{args.split}' only has {len(ds)} items")

    rng = random.Random(args.seed)
    indices = rng.sample(range(len(ds)), args.num)

    labels = ds.features.get("label")
    label_names = getattr(labels, "names", None)

    for i, idx in enumerate(indices, start=1):
        item = ds[idx]
        image = item["image"]
        label = item.get("label")
        if label_names is not None and label is not None:
            label_text = label_names[label]
        else:
            label_text = str(label) if label is not None else "unknown"
        safe_label = "".join(c if c.isalnum() or c in "-_" else "_" for c in label_text)
        filename = outdir / f"{i:02d}_{idx}_{safe_label}.png"
        image.save(filename)

    print(f"Saved {args.num} images to {outdir}")


if __name__ == "__main__":
    main()
