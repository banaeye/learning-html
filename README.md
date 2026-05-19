# novel2

`@novel-engine/*` packages を外部リポジトリから使うためのスターターノベルです。

このプロジェクトは `../novel` の monorepo 内ソースを直接 import せず、`vendor/*.tgz` へ pack した npm package として読み込みます。

開発時の詳しい設計メモとシナリオ方針は [CLAUDE.md](CLAUDE.md) を参照してください。

## Setup

```bash
npm install
npm run dev
```

## Update Engine Packages

`../novel` 側で engine package を変更したら、次のコマンドで build、pack、install をまとめて更新できます。

```bash
npm run refresh:engine-packages
```

## Structure

```text
src/
  App.tsx              GameHub + NovelEngineAdapter entry
  data/
    scenes.yaml        scenario and next_engine samples
    locations.yaml
    characters.yaml
    items.yaml
    flags.yaml
    commands.yaml
public/
  assets/              backgrounds, character sprites, audio, cg
vendor/
  *.tgz                local package tarballs from ../novel
```

## Engine IDs

`src/App.tsx` registers these engines:

- `novel`
- `maze_rpg`
- `runner_action`
- `memory_game`
- `flash_calc`
- `spot_difference`
- `timing_game`
- `code_lab`

Use the same IDs in `src/data/scenes.yaml` under `next_engine.id`.
