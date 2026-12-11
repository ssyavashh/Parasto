#!/usr/bin/env python3
"""CI helper: insert missing permissions into the generated AndroidManifest.xml.

`flutter create` generates a bare manifest; the app (and the flutter_v2ray
plugin) need INTERNET / ACCESS_NETWORK_STATE for the VPN tunnel.
"""
from pathlib import Path

manifest_path = Path("android/app/src/main/AndroidManifest.xml")
if not manifest_path.exists():
    raise SystemExit("AndroidManifest.xml not found")

text = manifest_path.read_text(encoding="utf-8")
needed = [
    "android.permission.INTERNET",
    "android.permission.ACCESS_NETWORK_STATE",
]
missing = [p for p in needed if f'android:name="{p}"' not in text]
if missing:
    lines = "\n".join(f'    <uses-permission android:name="{p}" />' for p in missing)
    idx = text.index("<application")
    text = text[:idx] + lines + "\n\n    " + text[idx:]
    manifest_path.write_text(text, encoding="utf-8")
    print(f"Added permissions: {', '.join(missing)}")
else:
    print("All needed permissions already present.")
