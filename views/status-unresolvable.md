# 登録簿：直せない（37 件）

このファイルは `register.toml` からの生成物です。手で編集しません。
（`python3 build.py` で作り直す）

状態が「直せない」の項目を集めた頁です。凍結された成果物の側に誤りがあります。もう直せません。

[目次](README.md)・[全件](../REGISTER.md)

### TI-002 —— 同梱を謳った検証スクリプトが存在しません

- **どこ** —— Trinity-Infinity Series I–III
- **DOI** —— [10.5281/zenodo.22058624](https://doi.org/10.5281/zenodo.22058624)
- **述べていたこと** —— the verification script (series1_verification.py) is distributed together with this PDF
- **何が問題か** —— 三本で合計 6 箇所そう述べているが、どの箇所のファイルも存在しません。配布物にも著者の手元にも残っていません
- **どうしたか** —— 書き直したものを「これがそれです」と称して置くことはしません。別に書いた突き合わせ（claims_audit.py 32 項目）を置きます
- **なぜ直せないか** —— PDF は Zenodo で公開済みで、もう直せません。元のスクリプトが何を計算していたかは、もう誰にも分かりません
- **見つけたのは** —— 著者（配布物の一覧を数えたとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/trinity-infinity/blob/main/ERRATA.md>
- **起きた** —— 2025-10
- **書いた** —— 2026-09-07
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### TI-004 —— 改訂版を指すつもりで初版の DOI を引いています

- **どこ** —— Trinity-Infinity Series II・III の参考文献
- **DOI** —— [10.5281/zenodo.22058777](https://doi.org/10.5281/zenodo.22058777)
- **述べていたこと** —— (Revised Edition). Zenodo. DOI: 10.5281/zenodo.17173703
- **何が問題か** —— 10.5281/zenodo.17173703 は 2025 年の初版の DOI です。改訂版は 10.5281/zenodo.22058624。読者は訂正前の版に辿り着きます
- **どうしたか** —— 正誤表に両方の DOI を明記し、正しいほうを README の先頭に出しました
- **なぜ直せないか** —— PDF は公開済みで直せません
- **見つけたのは** —— 著者（三本の参考文献欄を突き合わせたとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/trinity-infinity/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-07
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### TI-005 —— 参考文献に DOI がありません

- **どこ** —— Trinity-Infinity Series III の参考文献 [2]
- **述べていたこと** —— Series II: Extended Formalization and Further Illustrative Applications (Revised Edition). Zenodo.
- **何が問題か** —— DOI が続いていません。補うべきは 10.5281/zenodo.22058777
- **どうしたか** —— 正誤表に補うべき DOI を書きました
- **なぜ直せないか** —— PDF は公開済みで直せません
- **見つけたのは** —— 著者
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/trinity-infinity/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-07
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### TI-007 —— 初稿の出所が、三本のどこにも書かれていません

- **どこ** —— Trinity-Infinity Series I–III
- **DOI** —— [10.5281/zenodo.22058624](https://doi.org/10.5281/zenodo.22058624)
- **述べていたこと** —— This revision was prepared with drafting and mathematical-formalization assistance from Claude (Anthropic)
- **何が問題か** —— 著者が持っていたのは Ⅲ∞ が指定する範囲まで —— 三つのものを果てまで反復する —— です。Ⅲ が変数の個数（n = 3）を、∞ が反復して極限をとることを決めており、対象の型は記号がほぼ決めていました。しかし写像そのもの（巡回置換と固定した基準点への凸結合）も、不動点の存在も、収束も、定理も、記号からは何も出ません。そこを当てはめたのは言語モデル（ChatGPT / OpenAI）で、その出力が 2025年10月の初版になりました。なお記号のうち数学的に中身がある Ⅲ（＝ 3）は、Series III で意味が無いと証明された側であり、残ったのは ∞ の側（反復の極限）です。三本の開示文は改訂についての記述で、初稿がどう作られたかはどこにも書かれておらず、OpenAI も ChatGPT も一度も現れません。この系列の中心にある作用素 x ← DQx + (I − D)p が言語モデルの出力であるという事実は、「改訂の起草を手伝った」とは別の重さを持ちます。撤回された内容の説明にもなります —— 再現できるコードのない「98.7%」、ゲーム理論から気候政策まで広がる適用範囲、読むとおりには通らない証明は、いずれも生成された文章に特徴的な形です
- **なぜ直せないか** —— PDF は Zenodo で公開済みで、もう直せません。不実記載ではなく欠落です。なお規則違反ではありません —— 自己登録のプレプリントで、当時、開示義務は存在しませんでした。この項目により、TI-006 の「再発見」は「独立して到達した」という意味では当てはまらないことになります。当てはまるのは「言語モデルが標準的な構成を出力し、それが新規の枠組みとして公開された」という形です
- **見つけたのは** —— 著者（言語モデルの関与を洗い直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/trinity-infinity/blob/main/ERRATA.md>
- **起きた** —— 2025-10
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 証言

### SC-004 —— Zenodo に登録した説明文が、壊す先の数を一つ少なく述べています

- **どこ** —— errata-check v0.1.0（Zenodo のレコードの説明文）
- **DOI** —— [10.5281/zenodo.22649054](https://doi.org/10.5281/zenodo.22649054)
- **述べていたこと** —— breaking it in twelve distinct ways
- **何が問題か** —— v0.1.0 の時点で壊す先は 13 通りありました。README も .zenodo.json も 12 と述べており、そのまま登録されています。数え直したのは v0.2.0 を書き終えたときで、そのときには実際は 21 通りになっていました
- **どうしたか** —— 21 通りに揃え、名乗る数と実際の数を突き合わせる検査を tests/check_tool.py に足しました（60 → 63 項目）。以後この数はずれたら落ちます。直した中身は v0.2.0 として Zenodo に登録しました（10.5281/zenodo.22649899）
- **なぜ直せないか** —— v0.2.0 を出しても、v0.1.0 のレコードは残り、その説明文は誤ったままです。メタデータは技術的には編集できるが、Zenodo は公開後にファイルを差し替えられないため、説明だけ直すと置いてある v0.1.0 のファイルと食い違います。前の版は直さず、ずれのほうを記録します
- **見つけたのは** —— 著者（リリースの支度で数え直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/errata-check/blob/main/tests/check_tool.py>
- **起きた** —— 2026-09-07
- **書いた** —— 2026-09-07
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### PH-001 —— 三篇とも、自身の DOI を印字していません

- **どこ** —— 哲学の三篇（Nobility v2 / Manifesto / Fragmentarian）
- **DOI** —— [10.5281/zenodo.22058254](https://doi.org/10.5281/zenodo.22058254)
- **述べていたこと** —— （該当する記述が無い）
- **何が問題か** —— 三篇とも Zenodo に登録され DOI が付与されているのに、紙面のどこにも印字されていません。PDF が単体で出回ると、読者は正本にも改訂版にも辿り着けません
- **どうしたか** —— 正誤表に三篇の DOI を並べました。紙面に無いことは、検査で毎回確かめています
- **なぜ直せないか** —— PDF は公開済みで直せません。表紙に一行あれば済んだことです
- **見つけたのは** —— 機械（PDF から文字を取り出して探した）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-07
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### PH-002 —— 三篇とも、ORCID を印字していません

- **どこ** —— 哲学の三篇
- **述べていたこと** —— （該当する記述が無い）
- **何が問題か** —— 同姓同名との区別が紙面だけではつきません
- **どうしたか** —— 正誤表に ORCID を書き、検査数字が合っていることも確かめています
- **なぜ直せないか** —— PDF は公開済みで直せません
- **見つけたのは** —— 機械
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-07
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### PH-003 —— 改訂版が、初版の所在を示していません

- **どこ** —— The Nobility and Exemplarity of the Celibate Individual（v2）
- **DOI** —— [10.5281/zenodo.22058254](https://doi.org/10.5281/zenodo.22058254)
- **述べていたこと** —— Original version: 21 October 2025 | Revised version (v2): 22 August 2026
- **何が問題か** —— 初版がどこにあるかが書かれていません。DOI も URL もありません。読者は「改訂された」と知らされたうえで、何が改訂されたのかを確かめる手段を持ちません
- **どうしたか** —— 改訂で何が変わったかの記録は、リポジトリの側にあります
- **なぜ直せないか** —— PDF は公開済みで直せません
- **見つけたのは** —— 機械
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-07
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### PH-004 —— 表紙が挙げる頒布先のうち、一つが現在はありません

- **どこ** —— Manifesto of Imperial Selfhood（Revised and Expanded Edition）
- **DOI** —— [10.5281/zenodo.22057583](https://doi.org/10.5281/zenodo.22057583)
- **述べていたこと** —— Prepared for open-access distribution via Zenodo, Academia.edu, and ResearchGate.
- **何が問題か** —— 2026-09-08 に著者が所在を確かめました。Academia.edu はあります（https://independent.academia.edu/NemotoTakuya）。ResearchGate に著者が置いたものはありません。削除したあとに ResearchGate が SSRN の記録から自動生成した頁が二つあるが、同一人物が論文ごとに別人として登録されています（scientific-contributions/Takuya-Nemoto-2367530856 と -2367530944）。索引の側の名寄せの失敗です
- **なぜ直せないか** —— 紙面が誤っていたのではありません。書かれたあとに頒布先の一つが無くなり、そのあと索引が勝手に作り直しました。紙面は「頒布する」と述べており、いまそこにあるのは著者が置いたものではありません。加えてこの状態は向こうの都合でいつでも変わります —— 二つが統合されるかもしれないし、消えるかもしれません。凍結された紙面は、行ったり来たりする事実に追随できません。TI-002 とは向きが違う（あちらは紙面の側の誤り）が、直せない点は同じです
- **見つけたのは** —— 機械（未確認として検出）／著者（所在を確認）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/ERRATA.md>
- **起きた** —— 2026-09
- **書いた** —— 2026-09-07
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 証言

### PH-006 —— 三篇とも、英訳が言語モデルによるものであることを書いていません

- **どこ** —— 哲学の三篇（断章論・独身論・Manifesto）
- **DOI** —— [10.5281/zenodo.22058254](https://doi.org/10.5281/zenodo.22058254)
- **述べていたこと** —— expanding the author’s original conceptual outline into full prose / expand and copyedit the prose of the original manuscript / expand the exposition of each philosophical source
- **何が問題か** —— 原稿は三本とも日本語で書かれており、公開されている英文は言語モデルによる翻訳です。三篇の開示文は言語モデルに何をさせたかを列挙しているが、そこに翻訳がありません。expand（展開する）は言語が変換されたことを含意しないため、読者は「言語モデルが構想メモを英語の散文に展開した」までは読み取れても、「別の言語から移された」ことは読み取れません。翻訳に用いた道具も、記録が残っておらず著者の記憶でも特定できません（三篇とも Claude だけを挙げています）。TI-007 と NG-003 では道具を名指しできるが、それはその二つが最初期の使用で記憶に残っているためであり、哲学三篇はそうではありません。名指しできるかどうかは、確かさの度合いが違うのではなく、覚えているかどうかの差です
- **なぜ直せないか** —— PDF は Zenodo で公開済みで、もう直せません。直せるのは正誤表のほうです。なお規則違反ではありません —— 三篇はいずれも自己登録のプレプリントで、出版社も投稿規程も審査も契約も無く、当時、開示義務は存在しませんでした。規範そのものは 2023 年前半から存在していたが、それらは投稿する論文に掛かるものです。これは違反の記録ではなく、記載の欠落の記録です
- **見つけたのは** —— 著者（言語モデルの関与を洗い直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 証言

### PH-007 —— 引用した原典に、著者は当たっていません

- **どこ** —— 哲学の三篇（断章論・独身論・Manifesto）
- **DOI** —— [10.5281/zenodo.22058254](https://doi.org/10.5281/zenodo.22058254)
- **述べていたこと** —— カント、ニーチェ、ユンガー、ハイデガー、キルケゴール、アクィナス、アリストテレス、ディオゲネス・ラエルティオス、ショーペンハウアー、仏典、新約聖書ほかへの多数の引用
- **何が問題か** —— 著者はこれらの原典に当たっていません。内容は二次的な知識として把握しており、無関係なものを並べたのではないが、引いた本そのものを読んではいません。読者は引用を見たら「著者はこの本を読み、その主張に依拠している」と受け取ります —— これは出版社の規程でも言語モデルの開示規範でもなく、学術の文章が成立するための前提であり、掲載先に依存しません。二次的な知識で引く場合は「〜に引用されている」と断るのが作法だが、三篇はそう断っていません。捏造でも剽窃でもありません（典拠は実在し、主張は著者のもの）。壊れているのは一点 —— その本がその主張を支えているかを、誰も原典に当たって確かめていません。言語モデルがした verify は書誌情報の実在確認であって内容の確認ではありません
- **なぜ直せないか** —— PDF は Zenodo で公開済みで、もう直せません。直せるのは正誤表のほうです。開示でも解決しません —— 独身論と M は引用の割り当てを開示しているが（situate the paper's claims / identify and verify the bibliographic citations）、三本とも「著者は原典に当たっていない」とは述べておらず、読者は「著者が知っている文献の中に言語モデルが整理して配置した」と受け取ります。範囲は三篇すべてとしました。個別に原典へ当たったものがあれば、その分だけ狭めます
- **見つけたのは** —— 著者（引用の由来を洗い直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 証言

### PH-014 —— 自己立法としての自律と、他者に依らない自足を、一つの語で扱っています

- **どこ** —— The Nobility and Exemplarity of the Celibate Individual（v2）の要旨・第4節
- **DOI** —— [10.5281/zenodo.22058254](https://doi.org/10.5281/zenodo.22058254)
- **述べていたこと** —— the capacity to legislate for oneself the principles governing one's own life ／ is best exercised, I want to suggest, in a mode of living that does not make one's stable well-being hostage to the responsiveness of another person
- **何が問題か** —— 定義が述べているのは、生き方の原則を自分で立てるかどうかです。続く文が述べているのは、安定した幸福が他者に依るかどうかで、紙面も同じ段落で autarkeia（自足）に近いと書いています。二つは別の区別です。他者に依る生き方を、自分で立てた原則として選ぶことは、定義の上では自律です。定義からその提案は出ず、紙面は論証を足していません。段落の終わりでは、自律の語を自足の意味で使っています（exercising a specific kind of autonomy）。要旨の autonomous, self-sustained flourishing も二つを一つの句にしています。結論（範例的な選択肢の一つである）は、第4節の自足の論証だけでも立ちえます
- **なぜ直せないか** —— 凍結された PDF です。autonomy-and-self-cultivation の ERRATA の N9 に記録し、四つの句が紙面にあることを check_errata.py で固定しました
- **見つけたのは** —— Academia Co-scientist（言語モデルの研究補助）の出力。2026-11-12 に利用者から受け取り、Claude が紙面と照合しました
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-11-12
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### PH-015 —— The Great Formalisation に出した三篇の形式化の本文が、Lean の証明より多くを言っています

- **どこ** —— The Great Formalisation の三つの項目。nemoto-2026-celibate-individual、nemoto-2026-imperial-selfhood、nemoto-2026-fragmentarian-individualism
- **述べていたこと** —— 独身論の項目の結果の一つは「so the conclusion about reproduction does not support the conclusion about celibacy」と書いています。同じ項目の説明は「contraception separates them」と書いています。皇帝主義の項目の説明は、第 2 節が第 1 節の反照的な主権を普遍化したように読めます
- **何が問題か** —— 2027-01-02 に、結論を渡さない別の Claude の担当が、項目と Lean を突き合わせました。独身論の結果は、一つの世界の模型で、生殖しないことが独身を含意しないことしか証明していません。結論どうしの支えは形式化していません。Lean には避妊の述語も性行為の述語もありません。独身論の項目は、正誤表の N5 の後半（独身の擁護はエピクロスとショーペンハウアーだけで立つ）を落としています。皇帝主義の第 2 節の sovereign は任意の性質で、第 1 節の ReflexiveSovereignty とつながっていません。皇帝主義の universal_internal_order_not_shared_order は、人が内なる秩序を持つことについて何も言っていません。これは lean-all-papers のもとの定理からの欠けです。Lean の証明そのものは、サイトのコンパイラが受け付けています
- **なぜ直せないか** —— 項目の新しい版を出せるのは、項目を持つ鍵だけです。Claude は、その鍵を出したその日のうちに消しました。鍵を消したのは、誤りを確かめる前でした。サイトには、項目を取り下げる手段も書かれていません。誤りの一覧は、lean-all-papers の README の「Known faults in the published entries」の節にあります
- **見つけたのは** —— Claude Code（2027-01-02、結論を渡さない別の担当による突き合わせ）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/lean-all-papers/blob/main/README.md>
- **起きた** —— 2027-01-02
- **書いた** —— 2027-01-02
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### NG-001 —— 自身の DOI を印字していません

- **どこ** —— 海軍公報の史料ノート
- **DOI** —— [10.5281/zenodo.22055709](https://doi.org/10.5281/zenodo.22055709)
- **述べていたこと** —— （該当する記述が無い）
- **何が問題か** —— 原資料の参照コード（JACAR Ref. C12070491000）は正確に印字しているのに、自身の識別子だけが抜けています
- **どうしたか** —— 正誤表に DOI と Knowledge Commons の所在を書きました
- **なぜ直せないか** —— PDF は公開済みで直せません
- **見つけたのは** —— 機械
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/naval-gazette-notes/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-07
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### NG-003 —— 英訳が言語モデルによるものであることを書いていません

- **どこ** —— 海軍公報の史料ノート
- **DOI** —— [10.5281/zenodo.22055709](https://doi.org/10.5281/zenodo.22055709)
- **述べていたこと** —— Claude, a large language model developed by Anthropic, was used in planning the structure of this note and in editing its prose.
- **何が問題か** —— 史料に書かれている内容の英訳は言語モデル（ChatGPT / OpenAI）が行いました。開示文は Claude による構成の立案と散文の編集しか述べておらず、editing its prose は言語の変換を含意しません。読者は「著者が英語で書いたものを言語モデルが整えた」と受け取ります
- **なぜ直せないか** —— PDF は公開済みで直せません。ただし範囲は狭い —— 翻訳させたのは史料に書かれていることだけで、解釈も補足も文献の割り当ても含みません。この一式の中で最も範囲の狭い言語モデルの使用です。史料の選択・翻刻の検証・論旨の判断が著者の仕事であることは開示文のとおり正しい。規則違反ではありません。当時、開示義務は存在しませんでした
- **見つけたのは** —— 著者（言語モデルの関与を洗い直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/naval-gazette-notes/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 証言

### MR-001 —— 到達が独立でなかったと断定していますが、本文は確かめられないと述べています

- **どこ** —— Machine-mediated Rediscovery（SSRN、Sophaxis 2026.0002）の要旨・第4節・第7節
- **DOI** —— [10.2139/ssrn.7537983](https://doi.org/10.2139/ssrn.7537983)
- **述べていたこと** —— the case is neither a Mertonian multiple nor a rediscovery in the usual sense, because the arrival was neither independent nor human（要旨）／ this arrival was not independent in the relevant sense: the construction came from a model trained on text that may well include that literature（第4節）
- **何が問題か** —— 第7節は、it cannot be established which parts of the first preprint were generated, which were edited, and whether the model's output drew on the Friedkin–Johnsen literature と書いています。記録が支えるのは、独立だったと確かめられない、までです。独立ではなかった、はそれより強い主張です。第4節の根拠も may well include で、可能性の形です。要旨と第4節は、その可能性を断定の形に書いています。もう一つの根拠（人が結果に到達したのではなく、受け取った）は、この食い違いと関係なく立ちます
- **なぜ直せないか** —— SSRN で公開した PDF で、直せません。Sophaxis の写し（data/pdf/2026.0002v1.pdf）も、取り寄せたまま変えません。この論文には正誤表がないので、ここに記録します
- **見つけたのは** —— Academia Co-scientist（言語モデルの研究補助）の出力。2026-11-12 に利用者から受け取り、Claude が紙面と照合しました
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/sophaxis/blob/main/data/pdf/2026.0002v1.pdf>
- **起きた** —— 2026-09-30
- **書いた** —— 2026-11-12
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### MR-002 —— 一つの事例から、優先権の確認がすべて正当化の文脈へ移ると一般化しています

- **どこ** —— Machine-mediated Rediscovery の要旨・第3節・第8節
- **DOI** —— [10.2139/ssrn.7537983](https://doi.org/10.2139/ssrn.7537983)
- **述べていたこと** —— The whole burden of establishing that the result is not already known moves into the context of justification.（第3節）／ the check for priority, which used to be shared between the two contexts, now falls entirely on justification（第8節）
- **何が問題か** —— 事例は一つで、比べる群がありません。第7節自身が For these reasons the paper does not generalise と書いています。第3節と第8節は、その一般化をしています。人が独りで発見した場合にも、先行研究の確認が抜けることはありえます。機械が生成したことがこの抜けの原因だとは、示されていません。事例そのものも、すべて、を弱めます。第3節は the model supplied a pointer to the literature that the user did not follow と書いています。発見の文脈の側に、文献への手がかりが届いていました。言えるのは、この事例では確認が正当化の側で行われなかった、までです
- **なぜ直せないか** —— SSRN で公開した PDF で、直せません。Sophaxis の写し（data/pdf/2026.0002v1.pdf）も、取り寄せたまま変えません。この論文には正誤表がないので、ここに記録します
- **見つけたのは** —— Academia Co-scientist（言語モデルの研究補助）の出力。2026-11-12 に利用者から受け取り、Claude が紙面と照合しました
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/sophaxis/blob/main/data/pdf/2026.0002v1.pdf>
- **起きた** —— 2026-09-30
- **書いた** —— 2026-11-12
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### MR-003 —— 実装でしか見えなかったとした取り違えが、紙面だけを読んだ査読にも見えていました

- **どこ** —— Machine-mediated Rediscovery の要旨・第2.2節・第6節
- **DOI** —— [10.2139/ssrn.7537983](https://doi.org/10.2139/ssrn.7537983)
- **述べていたこと** —— Stage 7 exposed an error that could not have been seen on paper.（第2.2節）／ The confusion between norm and spectral radius could not have been found on paper at all（第6節）／ implementation, not reflection, exposed the error that mattered（要旨）
- **何が問題か** —— 比べたもののない反実仮想です。著者自身の記録に反例があります。EX-007 では、Stanford Agentic Reviewer が PDF だけを渡されて (DP)³ = (a₁a₂a₃)I を導き、Series II の縮小率が漸近率としてはゆるいことを示しました（trinity-infinity の ERRATA の N9）。ノルムとスペクトル半径の取り違えのうち、速さの側は紙面から見えていました。その記録は 2026-09-08 で、この論文の公開（2026-09-30）より前です。trinity-infinity の README も、この取り違えを、同じ講義が試験で問うところと書いています。立っているのは狭いほうの主張です。論文の仮定（巡回置換の Q と [0,1) の係数）のもとでは、収束するかどうかの判定は変わりません
- **なぜ直せないか** —— SSRN で公開した PDF で、直せません。Sophaxis の写し（data/pdf/2026.0002v1.pdf）も、取り寄せたまま変えません。この論文には正誤表がないので、ここに記録します
- **見つけたのは** —— Academia Co-scientist（言語モデルの研究補助）の出力。2026-11-12 に利用者から受け取り、Claude が紙面と照合しました
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/sophaxis/blob/main/data/pdf/2026.0002v1.pdf>
- **起きた** —— 2026-09-30
- **書いた** —— 2026-11-12
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### GW-001 —— 次元の公式の出所を、Allaart・Kong が挙げたものとは別の Raith の論文にしていました

- **どこ** —— Resolution of the Golden-Window Conjecture and Related Results on β-Transformations with a Hole and on the Trinity-Infinity Series II Game（Figshare）の Corollary 7.2 の証明と、文献の [17]
- **DOI** —— [10.6084/m9.figshare.35050300](https://doi.org/10.6084/m9.figshare.35050300)
- **述べていたこと** —— The dimension formula dim_H K_β(t) = h(K̃_β(t))/log β for all β > 1 is [AKgen, Lemma 6.2], stated there as deducible from Raith [17] (not read). [17] P. Raith, Hausdorff dimension for piecewise monotonic maps, Studia Math. (1989)
- **何が問題か** —— Allaart・Kong（arXiv 2411.03516v3）は、Lemma 6.2 の直前で can be deduced from Raith [26] と書いています。その [26] は、P. Raith, Continuity of the Hausdorff dimension for invariant subsets of interval maps, Acta Math. Univ. Comenian. (N.S.) 63 (1994) です。稿は、これとは別の 1989 年の論文を挙げていました。稿はどちらの論文も読んでいません。読んでいないものを、読んだ側の文献の番号と取り違えて写しました
- **どうしたか** —— 結論は変わりません。次元の公式は Allaart・Kong の Lemma 6.2 から引いており、Raith の論文はどちらも読んでいません。正しい出所は Raith 1994 です。golden-window-resolution の continuity/REFEREE.md と、continuity/ の稿の文献の節に書きました
- **なぜ直せないか** —— Figshare で公開した PDF は凍結しており、直しません
- **見つけたのは** —— Claude（2026-11-19 に、二つ目の稿を査読したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/golden-window-resolution/blob/main/continuity/REFEREE.md>
- **起きた** —— 2026-11-18
- **書いた** —— 2026-11-19
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### GW-002 —— Theorem D のあとの一文が、一般の r の窓を、Proposition 5.3 と表 1 とは違う形で書いていました

- **どこ** —— Resolution of the Golden-Window Conjecture and Related Results on β-Transformations with a Hole and on the Trinity-Infinity Series II Game（Figshare）の 4.4 節、Theorem D のあとの段落の最後の一文
- **DOI** —— [10.6084/m9.figshare.35050300](https://doi.org/10.6084/m9.figshare.35050300)
- **述べていたこと** —— With general r, the window is (δ_3(r), (1 + r)/3), non-empty iff r ≠ 2.
- **何が問題か** —— δ_3(r) = (√(1+4r) − 1)/2 は、r > 2 で 1 を超えます。r = 3 では 1.3028 です。割引因子は (0, 1) の中にあるので、r > 2 では窓に入る割引因子がありません。r = 2 では δ_3 = 1 です。稿の Proposition 5.3 も、k = 2 の辺で窓が開くのを k > r、すなわち r < 2 のときに限っています。上端も食い違っています。Proposition 5.3 は上端を U_2(r) = max(1/2, (1+r)/3) とし、表 1 は r = 1/4 の窓を (0.2071, 0.5000) と載せています。この一文の式では (0.2071, 0.4167) になります。Figshare に置いた数表 windows_three_players.csv の格子探索も、r = 1/4 と r = 1/2 の上端を 0.4991 としています。この一文が成り立つのは 1/2 ≤ r < 2 のときだけです
- **どうしたか** —— 窓は (δ_3(r), max(1/2, (1+r)/3)) で、空でないのは 0 < r < 2 のときです。稿の Proposition 5.3 と表 1 は、この形で書いています。Theorem D の三つの恒等式と、二つの閾値が δ_3(r) で一致することは変わりません。golden-window-resolution には正誤表が無いので、ここに書きます
- **なぜ直せないか** —— Figshare で公開した PDF は凍結しており、直しません
- **見つけたのは** —— Claude（2026-11-25 に、公開した稿の主張を自前の計算と稿の表・数表で突き合わせ直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/golden-window-resolution/blob/main/paper/golden-window-resolution.pdf>
- **起きた** —— 2026-11-18
- **書いた** —— 2026-11-25
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### GW-003 —— Remark 8.5 が、六つ目の族の分解が崩れる理由を λ < 0 としていましたが、崩れるのは λ > 1 のときです

- **どこ** —— Resolution of the Golden-Window Conjecture …（Figshare）の 8.2 節、Remark 8.5
- **DOI** —— [10.6084/m9.figshare.35050300](https://doi.org/10.6084/m9.figshare.35050300)
- **述べていたこと** —— For δ > 1/√2 the decomposition used for the sixth family fails (λ < 0)
- **何が問題か** —— 分解の係数は、Theorem 8.4 の証明で λ = (2δ − 1)/(2δe) と定めてあります。e は 1 − δ です。1/2 < δ < 1 では分子も分母も正なので、λ は正です。λ ≤ 1 は 2δ² ≤ 1 と同じで、δ ≤ 1/√2 のときに限ります。δ > 1/√2 で崩れるのは λ ≤ 1 のほうで、1 − λ が負になります。δ = 0.7072 では λ = 1.0006、δ = 0.71 では λ = 1.0199 です。証明は λ ∈ [0, 1] iff δ ≤ 1/√2 と正しく書いており、注意の括弧だけが向きを取り違えていました
- **どうしたか** —— 結論は変わりません。δ > 1/√2 で、六つ目の族の分解は崩れます。理由は λ > 1、すなわち 1 − λ < 0 です。golden-window-resolution には正誤表が無いので、ここに書きます
- **なぜ直せないか** —— Figshare で公開した PDF は凍結しており、直しません
- **見つけたのは** —— Claude（2026-11-25 に、公開した稿の主張を自前の計算と稿の表・数表で突き合わせ直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/golden-window-resolution/blob/main/paper/golden-window-resolution.pdf>
- **起きた** —— 2026-11-18
- **書いた** —— 2026-11-25
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### GW-004 —— Allaart・Kong の Theorem 1.4 を仮定を落として引き、文献の [22] に題を書いていませんでした

- **どこ** —— Resolution of the Golden-Window Conjecture …（Figshare）の 4.3 節の最後の段落と、文献の [5]・[22]
- **DOI** —— [10.6084/m9.figshare.35050300](https://doi.org/10.6084/m9.figshare.35050300)
- **述べていたこと** —— for the hole at 0 and fixed β the plateaus are identified in [5, Theorem 1.4]. ／ [22] D. Abreu, D. Pearce, E. Stacchetti, Econometrica (1990). DOI 10.2307/2938299.
- **何が問題か** —— Allaart・Kong（arXiv 2304.06892v3）の Theorem 1.4 は、Assume α(β) is eventually periodic で始まります。平坦部を特定しているのは、α(β) が最終的に周期的になる β についてだけです。稿は、この仮定を書かずに、固定した β 一般のこととして引いていました。稿の文献の節は、この論文を Section 1 と Lemmas 2.1–2.2 まで読んだとしており、Theorem 1.4 は Section 1 にあります。あわせて、文献の [22] には題がありません。DOI 10.2307/2938299 の記録の題は Toward a Theory of Discounted Repeated Games with Imperfect Monitoring で、Econometrica の 58 巻 5 号です
- **どうしたか** —— Theorem C の証明は、同じ論文の Lemma 2.1 を使っており、Theorem 1.4 には依っていません。Theorem 1.4 は、固定した β での類例として挙げたものです。正しくは「α(β) が最終的に周期的な β について、平坦部は [5, Theorem 1.4] で特定されている」です。[22] は D. Abreu, D. Pearce, E. Stacchetti, Toward a Theory of Discounted Repeated Games with Imperfect Monitoring, Econometrica 58(5) (1990) です。golden-window-resolution には正誤表が無いので、ここに書きます
- **なぜ直せないか** —— Figshare で公開した PDF は凍結しており、直しません
- **見つけたのは** —— Claude（2026-11-25 に、公開した稿の引用を、引いた論文の本文と DOI の記録で突き合わせ直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/golden-window-resolution/blob/main/paper/golden-window-resolution.pdf>
- **起きた** —— 2026-11-18
- **書いた** —— 2026-11-25
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### CA-001 —— Hawkes ほか 1998 の三人目の著者の姓を Jones とし、Blurton を名の頭文字にしていました

- **どこ** —— Celibacy, Attachment, and the Non-Reproducing Individual（SSRN）の参考文献
- **DOI** —— [10.2139/ssrn.7726682](https://doi.org/10.2139/ssrn.7726682)
- **述べていたこと** —— Hawkes, K., O’Connell, J. F., Jones, N. G. B., Alvarez, H., & Charnov, E. L. (1998).
- **何が問題か** —— 三人目の著者は Nicholas G. Blurton Jones で、姓は Blurton Jones です。本人の著書 Demography and Evolutionary Ecology of Hadza Hunter-Gatherers（DOI 10.1017/cbo9781107707030）は、OpenAlex の記録で著者を Nicholas Blurton Jones としています。その書評（DOI 10.1007/s12110-016-9280-9）の題も by Nicholas Blurton Jones です。稿の参考文献は Crossref の記録から組んでいます。Crossref の記録（DOI 10.1073/pnas.95.3.1336）は、名を N. G. Blurton、姓を Jones と分けています。PubMed（PMID 9448332）も姓を Jones としています。稿は、その分け方のまま Blurton を頭文字に縮めました。正しくは Blurton Jones, N. G. です
- **なぜ直せないか** —— SSRN で公開した PDF で、直せません。この論文には正誤表がないので、ここに記録します。照合したのは、SSRN に出した PDF（SHA-256 fdf8c1dee9b67b000810cf1c5d9c4f75ec4f6d0b0e9c74dede16c31d868d6eb1、submission-templates の記録）です。SSRN が配っている版は、作業の環境から開けず、突き合わせていません。occurred は Crossref の記録が作られた日です。SSRN が頁を公開した日は確かめていません
- **見つけたのは** —— Claude（2026-11-25 に、稿が引いた研究を PubMed の記録と突き合わせたとき）
- **証拠** —— <https://doi.org/10.2139/ssrn.7726682>
- **起きた** —— 2026-11-24
- **書いた** —— 2026-11-25
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### CA-002 —— 英語の要旨が、孤独感と社会的孤立が抑うつと死亡に結びつくことを、メタ分析が一貫して示すとしていました

- **どこ** —— Celibacy, Attachment, and the Non-Reproducing Individual（SSRN）の英語の要旨。日本語の要旨も同じことを書いています
- **DOI** —— [10.2139/ssrn.7726682](https://doi.org/10.2139/ssrn.7726682)
- **述べていたこと** —— Meta-analytic evidence consistently associates loneliness and social isolation with depression and mortality.
- **何が問題か** —— 稿が引くメタ分析のうち、社会的孤立と抑うつを結ぶのは Wu ほか 2022（PMID 36111305）だけです。対象は独居で、研究は七つです。その要旨の結論は、この結びつきを支えるのはいまのところ横断研究と少数の縦断研究だけだとしています。死亡のほうでも、Holt-Lunstad ほか 2010（PMID 20668659）では、独居かどうかの二値の指標が最も弱い予測因子でした。OR は 1.19、95% CI は 0.99–1.44 で、1 をまたいでいます。孤独感と抑うつ（Erzen・Çikrikci 2018）と、孤立・孤独感と死亡（Holt-Lunstad ほか 2015、PMID 25910392）は、引いた要旨のとおりです。本文の 3.1 節は、二つの限界をどちらも書いています。要旨だけが「一貫して」とまとめていました
- **どうしたか** —— 言えるのは次の二つまでです。孤独感と抑うつ、孤独感・社会的孤立と死亡の結びつきは、メタ分析が示しています。社会的孤立と抑うつの結びつきは、独居についての七つの研究のメタ分析一つに依っています
- **なぜ直せないか** —— SSRN で公開した PDF で、直せません。この論文には正誤表がないので、ここに記録します。照合したのは、SSRN に出した PDF（SHA-256 fdf8c1dee9b67b000810cf1c5d9c4f75ec4f6d0b0e9c74dede16c31d868d6eb1、submission-templates の記録）です。SSRN が配っている版は、作業の環境から開けず、突き合わせていません。occurred は Crossref の記録が作られた日です。SSRN が頁を公開した日は確かめていません
- **見つけたのは** —— Claude（2026-11-25 に、稿が引いた研究を PubMed の記録と突き合わせたとき）
- **証拠** —— <https://doi.org/10.2139/ssrn.7726682>
- **起きた** —— 2026-11-24
- **書いた** —— 2026-11-25
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### CA-003 —— 英語の要旨が、鳥と社会性昆虫の生殖しない手伝いを、血縁選択で説明されると言い切っていました

- **どこ** —— Celibacy, Attachment, and the Non-Reproducing Individual（SSRN）の英語の要旨
- **DOI** —— [10.2139/ssrn.7726682](https://doi.org/10.2139/ssrn.7726682)
- **述べていたこと** —— In biology, non-reproducing helpers in birds and social insects are explained by kin selection
- **何が問題か** —— 本文の 4.1 節は Cockburn 1998 を引き、鳥の手伝いの逆説が解けたという主張は早すぎるかもしれず、雄の手伝いでは血縁が強調されすぎてきたかもしれない、と書いています。Cockburn 1998 の要旨（DOI 10.1146/annurev.ecolsys.29.1.141）にも、may be premature と kinship may have been overemphasized for male helpers があります。4.1 節の判定も、生殖しない手伝いは typically 血縁の繁殖に寄与する、としています。日本語の要旨は「血縁選択（包括適応度）によって説明される例が鳥類や社会性昆虫に多くあります」で、例の多さとして書いています。英語の要旨だけが限定を落とし、手伝い一般が血縁選択で説明されるとしていました
- **どうしたか** —— 言えるのは、生殖しない手伝いの多くは血縁選択で説明されるが、鳥の雄の手伝いのように血縁だけでは説明が尽きない例もある、までです
- **なぜ直せないか** —— SSRN で公開した PDF で、直せません。この論文には正誤表がないので、ここに記録します。照合したのは、SSRN に出した PDF（SHA-256 fdf8c1dee9b67b000810cf1c5d9c4f75ec4f6d0b0e9c74dede16c31d868d6eb1、submission-templates の記録）です。SSRN が配っている版は、作業の環境から開けず、突き合わせていません。occurred は Crossref の記録が作られた日です。SSRN が頁を公開した日は確かめていません
- **見つけたのは** —— Claude（2026-11-25 に、稿が引いた研究を PubMed の記録と突き合わせたとき）
- **証拠** —— <https://doi.org/10.2139/ssrn.7726682>
- **起きた** —— 2026-11-24
- **書いた** —— 2026-11-25
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### CA-004 —— 本文の三か所で、引いた研究の要旨より強く書いていました

- **どこ** —— Celibacy, Attachment, and the Non-Reproducing Individual（SSRN）の 3.2 節・3.3 節・4.1 節
- **DOI** —— [10.2139/ssrn.7726682](https://doi.org/10.2139/ssrn.7726682)
- **述べていたこと** —— and that it led to relaxation and reduced stress when individuals actively chose to be alone（3.3 節）／ Hamilton’s rule, the central theorem of inclusive fitness (kin selection) theory（4.1 節）／ Muise, Schimmack and Impett (2015), across three studies (N = 30,645), found that the association between sexual frequency and well-being was significant only for people in relationships（3.2 節）
- **何が問題か** —— Nguyen ほか 2017（PMID 29072531）の要旨は、Study 4 について solitude could lead to relaxation and reduced stress と書いています。稿は could を落とし、led としていました。Bourke 2014（PMID 24686934）の要旨は a central theorem です。稿は the central theorem としていました。Muise ほか 2015（DOI 10.1177/1948550615616462）の要旨では、関係にある人だけで有意だったのは Study 1 の結果です。Study 2 と Study 3 は、はじめから関係にある人だけを対象にしています。稿は、三つの研究を通した結果として書いていました
- **どうしたか** —— 三か所とも、それぞれの節の判定は変わりません。独居を選んだときに緊張がほどけうること、Hamilton の規則が包括適応度の理論の中心の定理の一つであること、関係の外で性の頻度と幸福の結びつきが示されていないこと、が言えることです
- **なぜ直せないか** —— SSRN で公開した PDF で、直せません。この論文には正誤表がないので、ここに記録します。照合したのは、SSRN に出した PDF（SHA-256 fdf8c1dee9b67b000810cf1c5d9c4f75ec4f6d0b0e9c74dede16c31d868d6eb1、submission-templates の記録）です。SSRN が配っている版は、作業の環境から開けず、突き合わせていません。occurred は Crossref の記録が作られた日です。SSRN が頁を公開した日は確かめていません
- **見つけたのは** —— Claude（2026-11-25 に、稿が引いた研究を PubMed の記録と突き合わせたとき）
- **証拠** —— <https://doi.org/10.2139/ssrn.7726682>
- **起きた** —— 2026-11-24
- **書いた** —— 2026-11-25
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### TL-001 —— Zenodo に登録した道具のレコードに、言語モデルの利用が書かれていません

- **どこ** —— errata-check v0.1.0 / v0.2.0（Zenodo のレコード）
- **DOI** —— [10.5281/zenodo.22649899](https://doi.org/10.5281/zenodo.22649899)
- **述べていたこと** —— レコードの説明文は、道具が何を検査するかを述べています
- **何が問題か** —— この道具の実装は Claude Code（Anthropic）で書きました。九つのリポジトリのうち、errata-check だけが README にも Zenodo のレコードにも言語モデルの利用を書いていませんでした。いちばん書くべき場所です —— DOI が付いており、この一式の核として出しており、この登録簿の表には「実装は言語モデル」と書いてあるのに、道具自身は黙っていました
- **なぜ直せないか** —— Zenodo は公開後にファイルを差し替えられません。v0.1.0 と v0.2.0 のレコードは、この記載が無いまま残ります。README には書き、.zenodo.json にも入れたので、次に版を出せばレコードにも載ります。過去の二つは直りません。なお規則違反ではありません —— 自己登録の成果物で、当時、開示義務は存在しませんでした
- **見つけたのは** —— 著者（九つのリポジトリの開示を並べたとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/errata-check#ai-の利用>
- **起きた** —— 2026-09-07
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### TL-002 —— errata-check v0.3.0 のタグに、変更履歴が挙げた二つのファイルが入っていません

- **どこ** —— errata-check v0.3.0（タグ b2f3c7c と、Zenodo のレコード）
- **DOI** —— [10.5281/zenodo.22685687](https://doi.org/10.5281/zenodo.22685687)
- **述べていたこと** —— 変更履歴の 0.3.0 の欄は、足したものとして pyproject.toml と CONTRIBUTING.md を挙げていました。SUBMIT.md は、__version__ と CITATION.cff とタグの三つで版を揃えてあると書いていました
- **何が問題か** —— タグ v0.3.0 には pyproject.toml も CONTRIBUTING.md もありません。二つはタグの 28 分後のコミット 424f55d で足されています。タグの中の CITATION.cff は、版を 0.2.0 と名乗っています。v0.3.0 の番号が、変更履歴の説明と違う中身を指していました
- **なぜ直せないか** —— Zenodo は公開後にファイルを差し替えられません。タグも動かしません。変更履歴では二つを未リリースの欄へ移し、0.3.0 の欄にこの食い違いを書きました。次の版を出せば、三つの版の表記と二つのファイルが揃います。v0.3.0 の中身は、このまま残ります
- **見つけたのは** —— Claude（HAL にソフトウェアとして登録したあと、タグの中身を変更履歴と突き合わせたとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/errata-check/tree/v0.3.0>
- **起きた** —— 2026-09-10
- **書いた** —— 2026-09-29
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### PH-011 —— 物語的自己を退けていながら、物語論の文献を一つも挙げていません

- **どこ** —— 断片主義（Fragmentarian Spiritual Individualism）の参考文献欄、および第2節・第7節
- **述べていたこと** —— 近代の四つの構造的欠陥のひとつは物語的自己です
- **何が問題か** —— `narrative` は紙面に 15 回現れます。参考文献欄 16 件に、物語論の文献は一つもありません。Galen Strawson の `Against Narrativity` は**味方**であり、Ricœur・MacIntyre・Taylor は**相手**です。どれも 0 回です。同じ形の欠けが二つあります —— 第7節が自分で限界として挙げた「他者の倫理的要求との緊張」に対してレヴィナスもケアの倫理も正義論も無く、エックハルトとベーメについては一次文献だけで二次文献がありません。**退ける相手を挙げないことは、退けたことになりません**
- **なぜ直せないか** —— PDF は凍結されています。参考文献欄は印字されたままです。直せるのは正誤表のほうだけです（`autonomy` の `ERRATA` の `N8`）
- **見つけたのは** —— Stanford Agentic Reviewer（paperreview.ai）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/ERRATA.md>
- **起きた** —— 2026-09-10
- **書いた** —— 2026-09-10
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### PH-012 —— 表題が名の読みを与えているのに、本文は読みが確定していないと述べています

- **どこ** —— 海軍公報の史料ノート（大谷恒）の表題と要旨
- **DOI** —— [10.5281/zenodo.22055709](https://doi.org/10.5281/zenodo.22055709)
- **述べていたこと** —— A Naval Gazette Entry for Lieutenant Otani Tsune (大谷恒)
- **何が問題か** —— 要旨は `It does not establish the reading of his name` と述べています。読みが立たないと書いたうえで、表題が読みを与えています。`Tsune` は紙面に 5 回現れ、DOI の書誌もこの読みで登録されています。書誌に載るのは表題のほうです。ローマ字の方式も書いていません —— `大谷` はヘボン式で `Ōtani` だが、紙面は長音符を付けず `Otani` と 12 回書いています。あわせて、四等の英訳が二通りあります（勲章は `Fourth Class`、官報の見出しは `Fourth Order`）
- **なぜ直せないか** —— PDF は凍結されており、DOI の書誌も版に固定されています。直せるのは正誤表のほうだけです（`naval` の `ERRATA` の `E4`・`E5`・`E6`）
- **見つけたのは** —— Stanford Agentic Reviewer（paperreview.ai）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/naval-gazette-notes/blob/main/ERRATA.md>
- **起きた** —— 2026-09-10
- **書いた** —— 2026-09-10
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### PH-013 —— 史料ノートが、著者と対象の続柄を書いていません

- **どこ** —— 海軍公報の史料ノート（大谷恒）
- **DOI** —— [10.5281/zenodo.22055709](https://doi.org/10.5281/zenodo.22055709)
- **述べていたこと** —— この史料を選んだ理由を、紙面は述べていません
- **何が問題か** —— 大谷恒は著者の外曾祖父です（公報の大尉と報道の少佐の違いは、戦死による一階級の特進によるものと判断しています）。この一件を調べた動機は血縁です。紙面に `great-grandfather` も `曾祖父` も `relative` も一度も現れません。**誤りではありません** —— 書いていないことが事実に反しているわけではありません。ただし史料を扱う仕事で、なぜその一件を選んだのかを伏せたまま出すのは、来歴の開示として弱い。利益相反の申告と同じ性質の情報です
- **なぜ直せないか** —— PDF は凍結されています。直せるのは正誤表のほうだけです（`naval` の `ERRATA` の `N5`）。続柄は SSRN の論文頁の利益相反の申告欄と、`naval` の README に置いています
- **見つけたのは** —— Claude（利用者が続柄を明かしたことで分かった）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/naval-gazette-notes/blob/main/ERRATA.md>
- **起きた** —— 2026-09-10
- **書いた** —— 2026-09-10
- **記録の性質** —— 同時
- **誰が確かめられるか** —— 紙面

### TI-008 —— grim trigger の閾値を、Fudenberg & Maskin に帰していました

- **どこ** —— Trinity-Infinity Series I 第3節、および参考文献
- **DOI** —— [10.5281/zenodo.22058624](https://doi.org/10.5281/zenodo.22058624)
- **述べていたこと** —— This is a direct, closed-form application of the folk theorem for repeated games [Fudenberg & Maskin, 1986] ... only computing its threshold exactly for this triadic instance
- **何が問題か** —— 第3節がやっているのは、grim trigger を固定して一回逸脱の誘因制約が binding になる δ を閉形式で出すことです。ナッシュ復帰型スーパーゲームの標準論法で、出所は Friedman (1971) です。Fudenberg & Maskin (1986) が示したのは、割引つきで次元条件のもとに実現可能かつ個人合理的な利得集合の全体が δ → 1 で支持されるという特徴づけであり、**特定の戦略に対する閾値を定義していません**。印字されている「its threshold」の its が指すものが、その文献には存在しません
- **なぜ直せないか** —— 凍結された PDF です。Series II 第4節での同じ文献の引用は正しい —— そちらは利得集合の特徴づけそのものを使っています。**同じ文献が、一方では正しく、一方では誤って引かれています**
- **見つけたのは** —— Claude Code（利用者の依頼で、三本を通しで読み直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/trinity-infinity/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### TI-009 —— バナッハの不動点定理が、三本のどの参考文献欄にもありません

- **どこ** —— Trinity-Infinity Series I・II・III の参考文献欄
- **DOI** —— [10.5281/zenodo.22058624](https://doi.org/10.5281/zenodo.22058624)
- **述べていたこと** —— the Banach fixed-point theorem gives existence, uniqueness, and the stated convergence rate
- **何が問題か** —— 三本すべてが、定理の証明の中でバナッハの不動点定理を名指しで使っています。三本すべての参考文献欄に、その項目がありません。Series I は Euler 1735 も本文にのみ年号を置いて欄に項目がありません。この系列の方法は「証明したものと借りたものを区別する」です。その借りたほうの主軸が、三本とも欄に現れていません
- **なぜ直せないか** —— 凍結された PDF です。README の出典 11 件がこの穴を後から埋めているが、紙面は埋まりません。**数え上げるだけなので機械で当たっています** —— 本文が Banach を名指しし、参考文献欄に無いことを、PDF から取り出して確かめます（check_errata.py）
- **見つけたのは** —— Claude Code（利用者の依頼で、三本を通しで読み直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/trinity-infinity/blob/main/verification/check_errata.py>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### TI-010 —— 挙げた例が、その二文前に置いた条件を満たしていません

- **どこ** —— Trinity-Infinity Series II 第4節
- **DOI** —— [10.5281/zenodo.22058777](https://doi.org/10.5281/zenodo.22058777)
- **述べていたこと** —— every payoff profile in this hull with all three coordinates strictly above 2 is sustainable ... profiles such as (2,4,2) ... are also eventually sustainable
- **何が問題か** —— (2,4,2) は第1座標と第3座標が 2 に等しく、「strictly above 2」を満たしていません。自分が二文前に置いた条件の外にある点を、その条件が保証する例として挙げています。ミニマックス利得が 2 であることは同じ節が正しく導いています
- **なぜ直せないか** —— 凍結された PDF です。主張の中身は動きません —— 八点の凸包・体積 4.00・すべてが端点であることは claims_audit.py で確認済みです。条件も例も、単独では正しい。**組み合わせが成り立っていません**
- **見つけたのは** —— Claude Code（利用者の依頼で、三本を通しで読み直したとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/trinity-infinity/blob/main/ERRATA.md>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### PH-009 —— 否定的論証と肯定的論証が、避妊のところで繋がっていません

- **どこ** —— The Nobility and Exemplarity of the Celibate Individual（v2）第3節・第4節
- **DOI** —— [10.5281/zenodo.22058254](https://doi.org/10.5281/zenodo.22058254)
- **述べていたこと** —— 第3節が反出生主義から生殖の義務を否定し、第4節がエピクロスとショーペンハウアーから性行為そのものを退けます
- **何が問題か** —— 避妊がこの二つを切り離します。生殖を伴わない性行為は第3節の論証の射程外であり、第4節は反出生主義からの支えを一切受けずに単独で立たなければなりません。**紙面はそこに触れていません** —— `contracept` という語が一度も現れません。論証が崩れるわけではないが、二段の関係が書かれているより弱い。読者は第3節が第4節を支えていると受け取りえます。**あわせて、選んだ独身と、選べなかった性的不活発・アセクシュアリティ・アロマンティックを区別していません**（`asexual` も `involuntary` も紙面に無い）。区別が無ければ、選べなかったことを称揚する読みも成り立ちます
- **なぜ直せないか** —— 凍結された PDF です。ERRATA の N5・N6 に記録しました。紙面に現れない語そのものを機械で固定しており（111 項目）、**出てきたらその時点で書き直す番になります**
- **見つけたのは** —— Stanford Agentic Reviewer（paperreview.ai）と、こちらの照合
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/verification/audit.toml>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### PH-010 —— 参考文献に、本文から引かれていない項目があります

- **どこ** —— The Nobility and Exemplarity of the Celibate Individual（v2）の参考文献
- **DOI** —— [10.5281/zenodo.22058254](https://doi.org/10.5281/zenodo.22058254)
- **述べていたこと** —— Foucault, M. The History of Sexuality, Vol. 1
- **何が問題か** —— 本文からは引かれていません。紙面で `Foucault` が現れるのは参考文献欄の一行だけで、本文のどの主張もこの文献に依っていません。**著者は内容を把握していません** —— 書物は所有しているが読んでいません。したがって何を支えているかも、どう使ったかも書けません。「背景」でもありません —— 背景として働いてすらいません。読者は参考文献欄にある項目を「著者が用いたもの」と受け取るが、用いていません
- **なぜ直せないか** —— 凍結された PDF です。ERRATA の E8 に記録しました。**検査が見落としていました** —— 「宣言した典拠がすべて紙面にある」は、参考文献欄の行に文字列があれば通る作りでした。参考文献欄より前だけを見るように直し、**本文に出ない項目を宣言に書いて、新しく増えたら落ちる形にしました**。三篇を通して測って、本文に出ないのはこの一件だけです。**M の Jünger はウムラウト付きで、`junger` で探して誤検出していました** —— 綴りを合わせたら本文に 16 回出てきます
- **見つけたのは** —— Claude Code（引用を一件ずつ当たっていたとき）と、利用者の申告（内容を把握していないこと）
- **誤って通した検査** —— autonomy-and-self-cultivation/verification/check_references.py（参考文献欄の行に文字列があれば通る作りだった）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/verification/check_references.py>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-09
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面

### PH-008 —— 開示文が、著者には確かめられないことを断言しています

- **どこ** —— Manifesto of Imperial Selfhood（改訂版）の Declaration on the Use of Artificial Intelligence
- **DOI** —— [10.5281/zenodo.22057583](https://doi.org/10.5281/zenodo.22057583)
- **述べていたこと** —— No data, quotations, or sources were fabricated by the AI system in the course of this revision.
- **何が問題か** —— 同じ段落が、参考文献の照合そのものも言語モデルがやったと述べています —— `identify and verify the bibliographic citations listed in the References section against publicly available sources`。二つを並べると循環が残ります。捏造が無かったことを確かめたのは言語モデルであり、**著者は原典に当たっていません**（ERRATA の E6）。したがってこの断言は言語モデル自身の報告以外に根拠を持ちません。**開示文の中でいちばん重い一文です** —— 読者は「捏造は無かった」を、著者が確かめた事実として受け取ります
- **なぜ直せないか** —— 凍結された PDF です。書けたはずのことは二文で済みました —— 「照合は言語モデルが行いました。著者は原典に当たっていないため、独立には確かめていない」。E5 は書かれていないことの記録、E6 は原典に当たっていないことの記録、これは書かれていることの記録です。三つのうち、いちばん直接的に読者を誤らせます。二つの引用は紙面に印字されており、書き換えられたら check_errata.py が落ちます（111 項目）
- **見つけたのは** —— Claude Code（外部の査読が改訂版のものかを確かめるために開示文を読んだとき）
- **証拠** —— <https://github.com/cpsbvbng26-dotcom/autonomy-and-self-cultivation/blob/main/verification/audit.toml>
- **起きた** —— 2026-08
- **書いた** —— 2026-09-08
- **記録の性質** —— 再構成
- **誰が確かめられるか** —— 紙面
