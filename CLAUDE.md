# novel2 開発メモ

このプロジェクトは、`../novel` で作っている `@novel-engine/*` パッケージ群を、別リポジトリから npm package として使うためのサンプル兼、新しい学習ノベルです。

## 基本方針

- novel2 は外部利用者プロジェクトとして扱う。
- `../novel/packages/*` のソースを直接 import しない。
- engine を修正したい場合は `../novel` 側で直し、tarball を作り直して novel2 に入れる。
- novel2 側では基本的に、シナリオ YAML、アセット、アプリへの engine 登録だけを編集する。

## エンジン更新フロー

`../novel` 側で `@novel-engine/core`、`@novel-engine/hub`、`@novel-engine/code-lab` などを変更したら、novel2 で次を実行する。

```bash
npm run refresh:engine-packages
```

この script は `../novel` の全対象 package を build / pack し、`novel2/vendor/*.tgz` を更新して install する。

手動で一部だけ更新する例:

```bash
cd ../novel
npm run build -w @novel-engine/code-lab
npm pack -w @novel-engine/code-lab --pack-destination ../novel2/vendor
cd ../novel2
rm -rf node_modules/@novel-engine/code-lab node_modules/.vite/deps/@novel-engine_code-lab*
npm install --no-audit --ignore-scripts --legacy-peer-deps --omit=optional --prefer-offline ./vendor/novel-engine-code-lab-0.1.0.tgz
```

Vite が古い最適化キャッシュを掴むことがあるので、package を入れ直したら dev server を再起動する。

## 起動と確認

```bash
npm run dev
npm run build
```

dev server は通常 `http://localhost:5173/`。

`npm run build` では CodeMirror 由来で bundle size warning が出ることがある。現状は警告であり、動作エラーではない。

## オートセーブと続きから

1章では、ミッション開始ごとに単一のオートセーブを上書きする。
オートセーブは手動セーブスロットとは別枠で、タイトル画面の `オートセーブからはじめる` から直接再開できる。

YAML ではシーンに次を付ける。

```yaml
autosave: true
autosave_label: "紹介サイト: リストを作ろう"
```

`autosave_label` はオートセーブ表示名として使う。手動セーブは通常のスロット1〜10をそのまま使える。

## 構成

```text
src/
  App.tsx
  data/
    scenes.yaml
    locations.yaml
    characters.yaml
    flags.yaml
    items.yaml
    commands.yaml
public/
  assets/
    backgrounds/
    characters/
    audio/bgm/
    cg/
vendor/
  novel-engine-*.tgz
```

`src/App.tsx` では `GameHub` に以下の engine を登録している。

- `novel`
- `maze_rpg`
- `runner_action`
- `memory_game`
- `flash_calc`
- `spot_difference`
- `timing_game`
- `code_lab`

YAML の `next_engine.id` にはこの ID を使う。

## 現在の物語

テーマは、ケン、ユイ、田中メンターと一緒に HTML / CSS / JavaScript を学ぶノベル。

プロローグ:

- 団地前でケンと田村のおばちゃんが話す。
- HTML / CSS / JavaScript でサイトを作れると、自分の考えや好きなものを遠くの人にも見せられる。
- サイトは、お知らせ、案内、誰かの困りごとを助ける道具にもなる。
- ケンが「今日はCoderDojoでHTMLを書いてみます」と言い、`第1章へつづく` で CoderDojo へ移る。

第1章:

- CoderDojoで HTML / CSS / JavaScript の基礎を学ぶ。
- 田中メンターが短く具体的に説明し、CodeLab 課題に進む。
- HTML → CSS → JavaScript の基礎課題を進めたあと、団地のおばちゃんに見せる「CoderDojo紹介サイト」を完成させる。

## キャラクター口調

シナリオを書くときは、`../novel/STORY.md` のキャラクター設定に合わせる。

ケン:

- 思慮深く、セリフは短め。
- 心内語は「（……）」を使う。
- 大人には敬語。
- 大げさにしない。

ユイ:

- ケンを必ず「ケン」と呼ぶ。
- 明快に励ます。
- 短く、行動を後押しする。

田中メンター:

- 標準語。
- 助言は「まずこれを試してみ」型。
- 説教せず、具体的に短く。
- 代表語: 「デバッグも根気だよ」

田村のおばちゃん:

- ケンを「ケンちゃん」と呼ぶ。
- 「〜だよ」「〜だねえ」「〜やで」「〜やろ」など、やわらかい関西弁ニュアンス。
- 説教せず、ふふっと包む。

## シナリオ編集ルール

- メインのシナリオは `src/data/scenes.yaml`。
- 背景やキャラは `public/assets/` に置き、YAML では `backgrounds/...` や `characters/...` のように `assetsBaseUrl` からの相対パスで書く。
- `locations.yaml` の `entry_scene` は存在する scene ID にする。
- `next_scene`、choice の `next_scene`、`next_engine.return_scene` は必ず同じ `scenes.yaml` 内に存在させる。
- 講義シーンに説明画像を出すときは、message に `focus_overlay_image` を付ける。

例:

```yaml
- text: "「HTMLはタグで書くんだ」"
  voice_character_id: char_mentor
  focus_overlay_image: cg/html_tags.svg
```

## CodeLab の使い方

CodeLab は `next_engine.id: code_lab` で起動する。

```yaml
next_engine:
  id: code_lab
  config:
    stageId: html_first_button
    title: "HTML: ボタンを作ろう"
    mission: "HTMLにbuttonタグを追加しよう。"
    files:
      html: |
        <!doctype html>
        <html>
          <head>
            <meta charset="utf-8">
            <title>CoderDojo</title>
            <link rel="stylesheet" href="style.css">
            <script src="script.js" defer></script>
          </head>
          <body>
            <h1>CoderDojo</h1>
            <!-- ここにbuttonを書く -->
          </body>
        </html>
      css: "body { font-family: sans-serif; }"
      js: "// JavaScriptはここに書く"
    checks:
      - type: selector_exists
        selector: "button"
    hints:
      - speaker: mentor
        text: "まずこれを試してみ。<button>開始</button> だね。"
        focus:
          file: html
          line: 12
  return_scene: scene_after_html_check
```

CodeLab の現在の仕様:

- Preview は自動更新しない。
- `更新` ボタンを押すと、現在の HTML/CSS/JS が Preview に反映される。
- 編集後、未更新の間は `Preview *` と表示される。
- 未更新の変更がある間は `チェック` を押せない。
- HTML がフルHTMLの場合、`<link rel="stylesheet" href="style.css">` は CSS タブへ接続される。
- `<script src="script.js" defer></script>` は JS タブへ接続される。
- ヒントに `focus` がある場合、`ヒント` ボタンを押した後だけ対象タブと対象行が明滅する。
- `click_text_includes` check は、指定要素をクリックした後、対象要素のテキストに指定文字列が含まれるかを見る。

CodeLab の終了時に GameContext flags へ以下が書かれる。

- `code_lab_result_{stageId}`: `clear` または `give_up`
- `code_lab_attempts_{stageId}`: number
- `code_lab_completed_{stageId}`: boolean

シナリオ側では、CodeLab から戻った直後に dispatcher scene を置いて、クリア時とリトライ時を分ける。

```yaml
- id: scene_after_html_check
  messages: []
  branches:
    type: auto
    choices:
      - condition:
          flag: code_lab_completed_html_first_button
          value: true
        next_scene: scene_html_clear
      - condition: null
        next_scene: scene_html_retry
```

## 現在の CodeLab 課題

HTML:

- `stageId: html_first_button`
- フルHTMLを提示する。
- `head` に `style.css` と `script.js` へのリンクが入っている。
- `body` 内に `<button>` を追加する。

CSS:

- `stageId: css_button_style`
- CSSタブで `button` に `background-color: tomato;` と `border-radius: 8px;` を足す。
- HTMLは readonly。

JavaScript:

- `stageId: js_button_click`
- JSタブで `console.log("準備OK");` を書く。
- Console は Preview 下に固定表示される。
- HTML/CSSは readonly。

紹介サイト追加ミッション:

- `stageId: html_site_list`
  - `h2`、`ul`、`li` で「学べること」リストを作る。
- `stageId: html_site_link`
  - `<a href="#">くわしく見る</a>` を追加して、リンクと `href` 属性を学ぶ。
- `stageId: css_site_card`
  - `.profile-card` に `background-color: lightyellow;`、`padding`、`border-radius` を足してカード風にする。
- `stageId: js_site_welcome`
  - `querySelector`、`addEventListener`、`textContent` を使い、ボタンを押すと `#message` が「ようこそ！CoderDojoへ」に変わるようにする。

## アセット

現在 novel2 に配置している主なアセット:

- `public/assets/backgrounds/danchimae.jpg`
- `public/assets/backgrounds/coderdojo.jpg`
- `public/assets/audio/bgm/danchi.mp3`
- `public/assets/audio/bgm/coderdojo.mp3`
- `public/assets/characters/hero/*`
- `public/assets/characters/yui/*`
- `public/assets/characters/mentor/*`
- `public/assets/characters/obachan/*`
- `public/assets/cg/html_tags.svg`
- `public/assets/cg/css_style.svg`
- `public/assets/cg/js_console.svg`

本家 `../novel/public/assets` からコピーしたものが多い。

## 注意点

- `expression: talking` を通常表示に使わない。talking は発話中の一時表情として扱う。
- 田中メンターが喋り終わっても talking の絵になる場合は、YAML の scene characters に `expression: talking` が混ざっていないか確認する。
- engine 側では防御として、発話中でない `talking` は `normal` で表示するようにしている。
- package 更新後は dev server を再起動する。
- `node_modules/.vite/deps/@novel-engine_*` が古い場合は削除して再起動する。
