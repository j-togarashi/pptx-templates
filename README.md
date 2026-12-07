# pptx-templates

スライドの「型（テンプレート）」と「ルール」を分けて蓄積し、PowerPointで直接編集できるネイティブPPTXを生成するスキルです。

- **型カタログ** `templates/catalog.json` — よくあるスライドの型98種（93種はレンダラー実装済み、5種は蓄積のみ）
- **ルール集** `rules/RULES.md` — リード文・強調・グラフ・表・表記などの暗黙のルールを出典付きで整理
- **レンダラー** `scripts/build_pptx.py` — デッキJSON（型＋スロット）→ PPTX（python-pptx、テキスト・図形・表・グラフはすべてネイティブオブジェクト）
- **lint** `scripts/lint_deck.py` — 箇条書きの長さ・句点・弱いリード文・出所漏れなどを機械チェック

## 使い方

```bash
pip install python-pptx
python3 scripts/lint_deck.py examples/showcase_deck.json
python3 scripts/build_pptx.py examples/showcase_deck.json out.pptx
```

デッキJSONの書き方と型の選び方は [SKILL.md](SKILL.md)、新しい型・ルールの追加方法は [references/adding-templates.md](references/adding-templates.md) を参照してください。

## サンプル

- `examples/sample_deck.json` — 基本14型
- `examples/showcase_deck.json` — 追加44型のショーケース（データはすべて説明用の架空データ）

## 出典について

初期の型とルールは、公開されているスライド作成の知見（X投稿10件）を調査して抽出・再構成したものです。出典と抽出対応表は `research/x-posts/SOURCES.md` にあります。投稿本文・画像そのものはリポジトリに含めていません。

## 参考にしたもの

コンサル型の型（全体マップ・章扉・軸ボックスの表・意思決定ページ等）と作成工程
（出典メモ・機械チェック・フレッシュアイ・レビュー）は
[carnot-tech/jinba-consulting-pptx-skill](https://github.com/carnot-tech/jinba-consulting-pptx-skill)
の考え方を参考に、自前で再構成・実装したものです。同リポジトリは PolyForm Noncommercial
ライセンスのため、コード・文章の転載はしていません。

外資コンサル各社（McKinsey / BCG / Bain / Big4 / Accenture 等）が公式公開している
レポートと、Xアカウント @taku_ppt の投稿画像も調査し、型の構造と作法を抽象化して
取り込んでいます。各社の文章・図・デザインの転載はしていません。
出典対応は `research/foreign-firms/SOURCES.md` と `research/taku-ppt/SOURCES.md`。

## ライセンス

MIT（[LICENSE](LICENSE) を参照）
