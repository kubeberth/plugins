#!/usr/bin/env python3
"""Package all KubeBerth official plugins into dist/<id>-<version>.tgz and generate index.json."""

import argparse
import datetime
import hashlib
import json
import os
import pathlib
import tarfile
import yaml


ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGINS_DIR = ROOT / "plugins"
DIST_DIR = ROOT / "dist"


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def package_plugin(plugin_dir: pathlib.Path, dist_dir: pathlib.Path, base_url: str) -> dict:
    manifest_path = plugin_dir / "plugin.yaml"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Missing plugin.yaml in {plugin_dir}")

    doc = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    meta = doc.get("metadata") or {}
    spec = doc.get("spec") or {}

    pid = meta.get("id") or plugin_dir.name
    version = str(meta.get("version") or "0.1.0")
    tar_name = f"{pid}-{version}.tgz"
    tar_path = dist_dir / tar_name

    with tarfile.open(tar_path, "w:gz") as tf:
        for item in sorted(plugin_dir.rglob("*")):
            if item.name.startswith("."):
                continue
            arcname = f"{pid}/{item.relative_to(plugin_dir).as_posix()}"
            tf.add(item, arcname=arcname)

    digest = sha256_file(tar_path)
    size_bytes = tar_path.stat().st_size
    pkg_url = f"{base_url.rstrip('/')}/{tar_name}" if base_url else f"dist/{tar_name}"

    return {
        "id": pid,
        "name": meta.get("name", pid),
        "displayName": meta.get("displayName", pid),
        "displayNameZh": meta.get("displayNameZh", meta.get("displayName", pid)),
        "version": version,
        "category": meta.get("category", "general"),
        "license": meta.get("license", "Apache-2.0"),
        "homepage": meta.get("homepage", f"https://github.com/kubeberth/plugins/tree/main/plugins/{pid}"),
        "description": meta.get("description", ""),
        "descriptionZh": meta.get("descriptionZh", meta.get("description", "")),
        "type": spec.get("type", "ui-page"),
        "displayTier": spec.get("displayTier", "infrastructure"),
        "gatewayKind": spec.get("gatewayKind", ""),
        "installMode": spec.get("installMode", "builtin-capability"),
        "targetNamespace": spec.get("targetNamespace", ""),
        "uiSlots": spec.get("uiSlots") or [],
        "capabilities": spec.get("capabilities") or [],
        "aiTools": spec.get("aiTools") or [],
        "images": spec.get("images") or [],
        "manifests": spec.get("manifests") or [],
        "configSchema": spec.get("configSchema") or [],
        "packageUrl": pkg_url,
        "sha256": digest,
        "sizeBytes": size_bytes,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--base-url",
        default="https://github.com/kubeberth/plugins/releases/latest/download",
        help="Base URL prefix for packageUrl in index.json",
    )
    args = parser.parse_args()

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    entries = []
    for pdir in sorted(PLUGINS_DIR.iterdir()):
        if pdir.is_dir() and (pdir / "plugin.yaml").exists():
            entry = package_plugin(pdir, DIST_DIR, args.base_url)
            entries.append(entry)
            print(f"[OK] {entry['id']}@{entry['version']} ({entry['sizeBytes']} B) sha256={entry['sha256'][:12]}...")

    index_doc = {
        "apiVersion": "kubeberth.io/v1alpha1",
        "generatedAt": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repository": "https://github.com/kubeberth/plugins",
        "plugins": entries,
    }

    index_path = ROOT / "index.json"
    index_path.write_text(json.dumps(index_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (DIST_DIR / "index.json").write_text(index_path.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"[DONE] Wrote {index_path} with {len(entries)} plugins.")


if __name__ == "__main__":
    main()
