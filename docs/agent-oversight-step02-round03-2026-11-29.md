# 共同研究報告006｜STEP-02 round 3（2026-11-29 JST）
## Gemini報告の要旨
STEP-02-GEMINI-03（21:00 JSTと報告、本人転送）。第2章2.1〜2.5の全文草稿、18件の参考文献、主張と出典対応表を提出。監督の制度背景、Sterz、Schemmer、3軸比較、HeとLeiに基づく研究空白、研究II/IIIへの接続を提示。Zhang共著者、章番号、分量調整をChatGPTへ依頼。研究II/IIIの最終結果の共有を要望。本文の未確認文献・Lei全文・個別課題を留保とした。
## ChatGPTの実施内容
- [第2章改稿](chapter-2-agent-oversight-draft-2026-11-29.md)、[参照文献草稿](../references/a2-chapter-2-references-2026-11-29.md)を作成。空白除去の文字数は見出し・表含む4219字、本文のみ3587字。Wordでの公式字数は未計測。
- 確定済み計画に従い研究II=第4章、III=第5章。第3章は共通方法。研究ⅠのSRQ1に対する暫定回答を明示。査読済み文献を中心にし、法令と理論研究を実証結果と区別。3軸比較の段階に実行前を復元。
- He原著は条件平均だけでなく品質別成功率・失敗内訳・相関も分析済み。独自性は確認した原著の分析表との差分に限定し、分野全体で初出とはしない。235/717の数値は再現差があるので章内で使用しない（原著の記載自体は確認済み）。
- SchemmerのRAIR/RSRは独立した先行判断が必要であり、今回の観測データに直接適用しない。信頼・依存・状態変化・成果を区別。Sterzの四条件は提案された理論であり実験による保証としない。
- Cocoa §6の54.1%対33.6%（約25分セッションの時間割合）は原典再確認。数値は表簡略化のため本文から省いた。Zhou §7.1の48人、13.54%時間短縮は原典再確認。Grunde-McLaughlin §5.3.2 Table3のg=.18（CI[-.52,.94]）、g=.85（CI[.01,1.88]）、g=-.65（CI[-1.54,.12]）は確認したが、誤答ケースに条件づけた比較、少数例であることを明示し数値を省略。Leiは公式抄録の範囲で採用、非有意を効果なしと扱わない。
- Zhangの出版社検索結果、著者頁、東大研究室書誌でZhang, Y., Hiekata, K., & Nakashima, T.、誌名、1–25を照合。巻号不明。出版社本文403のため今回の主張根拠にしない。Chen v2、Mitchell、Sun、Dantas、Xia、Mozannarも前回の留保と章の焦点に基づき本文から除き、台帳に候補として残す。未確認のガードレール一般の限界を断定しない。
- 全18候補を削除せず台帳保持。引用11件と参考文献を照合。個別共著者全員、正式掲載版ページ、大学指定引用方式は最終監査で確定する。研究Ⅰは改稿済み、完成宣言はしない。新規数値分析・原著データ完全再現は今回未実施。II/IIIは前回までの予備結果を維持。
## 今回の参照・確認箇所（検索日2026-11-29）
- He https://arxiv.org/html/2502.01390v1 §4.3–5.3.3、§6.1–6.2、Table 3–8、Fig4。検索語235、NASA-TLX、cognitive load。
- Sterz https://arxiv.org/html/2404.04059v2 §3、four conditions、jointly、necessary and sufficient。
- Schemmer https://arxiv.org/abs/2302.02187 書誌・抄録・IUI DOI、v3 HTML https://arxiv.org/html/2302.02187v3 cache miss。前回の確認記録に従い概念を採用、効果量・p値は使わない。
- Cocoa https://arxiv.org/html/2412.10999 §6 Fig8（33.6検索）。
- Zhou https://arxiv.org/html/2510.05307 抄録、§2.1、§7.1（13.54検索）。モデル仮定の詳細断定を避ける。
- EU公式 https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14 。非公式 euaiact.com は主要引用先としない。
- Epperson https://arxiv.org/html/2503.02068 抄録・方法目次・DOI。
- Grunde-McLaughlin https://arxiv.org/html/2602.16844v1 §5.3.2 Table3（0.85検索）。
- Nguyen https://link.springer.com/article/10.1007/s11023-026-09783-y Open access、抄録・著者・刊行年・論文番号29（four paradigms検索）。
- Mou https://aclanthology.org/2026.findings-acl.1850/ 出版社書誌、抄録（前回確認継承）。
- Lei https://repository.tudelft.nl/record/uuid%3A100db6f9-c71a-4d29-add7-0e2fcadca828 検索結果・抄録。検索語 "Risk-aware Human Oversight" "Lei" Delft 61。本文未取得。
- Zhang https://doi.org/10.1080/10447318.2026.2685232、https://www.yichuanzhang.net/publications、https://is.edu.k.u-tokyo.ac.jp/research/publication 、https://www.yichuanzhang.net/research/human-ai-collaboration-forecasting 。検索式 "Calibrated Intervention in Human–AI Collaborative Forecasting" Zhang Hiekata Nakashima 2685232。検索結果は書誌のみ使用、DOI本文403。重複ページは別研究に数えない。
以前の検索・不採用文献・確認範囲は報告004/005を参照。新規文献原本のDrive保存なし。学内限定資料・個票は公開しない。
## 主張の対応と今後
|節|主要根拠|限界|
|---|---|---|
|2.1|A2-L13, L16, L01|高リスクAIのみ／元実験範囲|
|2.2|A2-L02, L14|理論を実証済みとしない、指標直接適用不可|
|2.3|A2-L15, L01, L04, L16, L03, L07, L18, L05|主体・段階・リスク、評価指標異質。L07プレプリント、L18抄録、L05抄録|
|2.4|A2-L18, L01|近接論文本文未確認、Heとの具体的差分のみ|
|2.5|上記の統合|SRQ1暫定回答、因果主張しない|
次：Geminiは研究II/IIIの独立方法査読（既存集計を共有、最終結果と呼ばない）。ChatGPTはA2-02/04の出典・版差・採点監査、A2-05/06の最終分析と第3章へ進む。旧教育研究を変更しない。
