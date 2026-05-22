#!/usr/bin/env python3
"""VoiceVox を使ってシナリオの音声ファイルを一括生成するスクリプト。

ファイル名: SHA-1(テキスト_speakerId).mp3
出力先: public/assets/voicevox/
"""

import hashlib
import json
import sys
import time
import urllib.request
import urllib.parse
import urllib.error
from pathlib import Path

import yaml

VOICEVOX_BASE = "http://localhost:50021"
OUTPUT_DIR = Path(__file__).parent.parent / "public" / "assets" / "voicevox"
DATA_DIR = Path(__file__).parent.parent / "src" / "data"


def sha1_hex(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def voice_filename(voice_text: str, speaker_id: int) -> str:
    return sha1_hex(f"{voice_text}_{speaker_id}") + ".mp3"


def voicevox_synthesize(text: str, speaker_id: int):
    try:
        url = f"{VOICEVOX_BASE}/audio_query?text={urllib.parse.quote(text)}&speaker={speaker_id}"
        req = urllib.request.Request(url, method="POST")
        with urllib.request.urlopen(req, timeout=10) as res:
            query = json.loads(res.read())

        body = json.dumps(query).encode("utf-8")
        req2 = urllib.request.Request(
            f"{VOICEVOX_BASE}/synthesis?speaker={speaker_id}",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req2, timeout=30) as res2:
            return res2.read()
    except Exception as e:
        print(f"  ERROR: {e}", file=sys.stderr)
        return None


def collect_voice_lines(scenes, characters):
    """(text, speaker_id, scene_id) のリストを返す。重複テキストは除外。"""
    seen: set[str] = set()
    lines: list[tuple[str, int, str]] = []
    for scene in scenes:
        scene_id = scene.get("id", "")
        for msg in scene.get("messages", []):
            char_id = msg.get("voice_character_id")
            if not char_id:
                continue
            char = characters.get(char_id)
            if not char or not char.get("voicevox_speaker_id"):
                continue
            text: str = msg.get("voice_text") or msg.get("text", "")
            if not text:
                continue
            speaker_id: int = char["voicevox_speaker_id"]
            key = f"{text}_{speaker_id}"
            if key in seen:
                continue
            seen.add(key)
            lines.append((text, speaker_id, scene_id))
    return lines


def main() -> None:
    scenes_yaml = DATA_DIR / "scenes.yaml"
    chars_yaml = DATA_DIR / "characters.yaml"

    with open(scenes_yaml, encoding="utf-8") as f:
        scenes_data = yaml.safe_load(f)
    with open(chars_yaml, encoding="utf-8") as f:
        chars_data = yaml.safe_load(f)

    scenes: list = scenes_data.get("scenes", [])
    characters: dict = {c["id"]: c for c in chars_data.get("characters", [])}

    lines = collect_voice_lines(scenes, characters)
    print(f"対象音声: {len(lines)} 件")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    ok = skip = err = 0
    for i, (text, speaker_id, scene_id) in enumerate(lines, 1):
        filename = voice_filename(text, speaker_id)
        out_path = OUTPUT_DIR / filename
        if out_path.exists():
            print(f"[{i:3}/{len(lines)}] SKIP  {filename}  ({scene_id})")
            skip += 1
            continue

        print(f"[{i:3}/{len(lines)}] GEN   {filename}  spk={speaker_id}  {text[:40]!r}")
        audio = voicevox_synthesize(text, speaker_id)
        if audio:
            out_path.write_bytes(audio)
            ok += 1
        else:
            err += 1
        time.sleep(0.1)

    print(f"\n完了: 生成={ok}  スキップ={skip}  エラー={err}")


if __name__ == "__main__":
    main()
