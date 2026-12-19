---
name: category-theoretic-translation
description: Translate category-theory terms into entry-level metaphors from logic, type theory, and programming, marking each translation as exact, approximate, or without equivalent, and stating where the metaphor breaks. Use when the user asks what a category-theory term means, asks to convert category-theory wording into logic or programming wording, or pastes category-theory text to be explained.
---

# 圏論語の入口比喩への変換

圏論の語を、論理学・型理論・プログラミングの入口の比喩へ変換する。
目的は圏論の厳密な講義ではなく、実務と理解に必要な意味を保ったまま
馴染みのある言葉へ置き換えることである。

## 手順

- まず入口の比喩を一文で置く。例：デカルト閉圏は
  「型付きプログラミング言語が住める世界」。
- 次に型理論・プログラミング語と論理学語を添える。
  カリー＝ハワード＝ランベック対応が効く範囲では正確に変換できる。
- 正確さを「正確／近似／対応語なし」で明示する。
  厳密な同義語として無損失に交換できると主張しない。
- 比喩が壊れる境界は、結論や実装に影響する場合に限って示す。
  境界が結論を変えない場合は省略してよい。
- 辞書 `references/terms.md` に項目があればそれを正とし、
  無ければ同じ形式で新規に変換し、必要なら辞書へ追加を提案する。
- Palantir Ontology への対応は、ユーザーの文脈がそちらにある場合だけ添える。
  Object Type／Function／Action への対応は近似であり、等式ではない。

## 守ること

- 比喩を定義と取り違えない。モナド＝可能性 `◇` は Maybe／List に効く
  入口の比喩であり、State／Reader／Writer／IO を含むモナド一般の定義ではない。
  論理側の正確な形は lax modality `◯` で、S4的な `◇` と二重否定 `¬¬` はその具体例。
- 偽の友人に注意する。圏論の「対象」は実体とは限らず、「射」は因果関係とは限らず、
  「関手」は通常の関数ではなく、「自然」は自然界の意味ではない。
- 文脈依存の語は文脈を明示する。例：C-モノイドは、型付き計算の文脈では
  「型が1つだけの世界」（型なしラムダ計算のモデル）を指すが、
  別の文脈では圏 `C` の中のモノイド対象などを指しうる。
- 対応語なしの語（Kan拡張、トポス、∞圏、層、導来圏など）は、
  比喩で近似できる範囲と、失われるものを分けて示す。
  依存型理論へ符号化できても、それは概念の消去ではなく言い換えである。

## 出力形式

- 短い質問には、比喩一文＋翻訳＋必要な境界だけを返す。
- 長い文章の変換では、語ごとに「圏論語 → 比喩／型理論語／論理学語（正確さ）」
  の形で並べ、最後に全体として失われるものを一文で示す。
