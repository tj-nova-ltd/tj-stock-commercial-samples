#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Schema.org ImageObject (Google Licensable Rich Results) Validator.
Validates local JSON-LD files or live HTML pages against Google Image
Licensable requirements (license, acquireLicensePage, contentUrl, creditText,
copyrightNotice, creator).
"""

import argparse
import json
import re
import sys
import urllib.request
from typing import Any, Dict, List


REQUIRED_FIELDS = ("contentUrl", "license", "acquireLicensePage")
RECOMMENDED_FIELDS = ("creditText", "copyrightNotice", "creator", "name", "encodingFormat")


def extract_jsonld_from_html(html: str) -> List[Dict[str, Any]]:
    """Extract all JSON-LD blocks from an HTML string."""
    blocks = re.findall(
        r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        html,
        flags=re.S | re.I,
    )
    parsed = []
    for raw in blocks:
        raw = raw.strip()
        if not raw:
            continue
        data = json.loads(raw)
        if isinstance(data, list):
            parsed.extend(data)
        elif isinstance(data, dict):
            if isinstance(data.get("@graph"), list):
                parsed.extend(data["@graph"])
            else:
                parsed.append(data)
    return parsed


def validate_image_objects(nodes: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Validate ImageObject entries for Google Licensable compliance."""
    images = [n for n in nodes if isinstance(n, dict) and n.get("@type") == "ImageObject"]
    results = []
    for idx, img in enumerate(images, 1):
        missing_req = [k for k in REQUIRED_FIELDS if not img.get(k)]
        missing_rec = [k for k in RECOMMENDED_FIELDS if not img.get(k)]
        results.append({
            "index": idx,
            "id": img.get("@id") or img.get("url") or img.get("contentUrl"),
            "pass": len(missing_req) == 0,
            "missingRequired": missing_req,
            "missingRecommended": missing_rec,
        })
    return {
        "imageObjectCount": len(images),
        "allPassed": len(images) > 0 and all(r["pass"] for r in results),
        "results": results,
    }


def load_source(target: str) -> List[Dict[str, Any]]:
    """Load JSON-LD nodes from an HTTP(S) URL or local .json / .html file."""
    if target.startswith(("http://", "https://")):
        req = urllib.request.Request(target, headers={"User-Agent": "TJ-Licensable-Validator/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            html = resp.read().decode("utf-8", errors="replace")
        return extract_jsonld_from_html(html)
    with open(target, "r", encoding="utf-8") as fp:
        raw = fp.read()
    if target.lower().endswith(".json"):
        data = json.loads(raw)
        if isinstance(data, dict) and isinstance(data.get("@graph"), list):
            return data["@graph"]
        return data if isinstance(data, list) else [data]
    return extract_jsonld_from_html(raw)


def main():
    parser = argparse.ArgumentParser(description="Validate Schema.org ImageObject Licensable markup")
    parser.add_argument("target", help="URL (https://...) or local .json / .html path")
    args = parser.parse_args()
    nodes = load_source(args.target)
    report = validate_image_objects(nodes)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    sys.exit(0 if report["allPassed"] else 1)


if __name__ == "__main__":
    main()
