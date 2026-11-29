# 文献レビュー台帳（正本）

## 2026-11-29｜第2章改稿時の採否更新
- [第2章草稿](../docs/chapter-2-agent-oversight-draft-2026-11-29.md)、[引用11件](a2-chapter-2-references-2026-11-29.md)、[監査記録](../docs/agent-oversight-step02-round03-2026-11-29.md)。18候補は保持。L17の共著者 Zhang, Y., Hiekata, K., & Nakashima, T. を東大研究室書誌・著者頁で照合、1–25、巻号未確認、本文403。本文では保留。L06/08/09/10/11/12も本文から外す。L05は抄録範囲、L18は公式抄録範囲で限定引用。L03/04/16は限定採用。引用書式・掲載版照合未完。
---

## 2026-11-29｜STEP 2 round 2 近接研究の確認補足（現行18件、ID不変）
[監査報告](../docs/agent-oversight-step02-round02-2026-11-29.md)を参照。以下の差分が前回の確認状況に優先する。
|ID|書誌・確認範囲の更新|判定・用途|
|---|---|---|
|A2-L14|Schemmer, Kühl, Benz, Bartos & Satzger (2023), IUI 2023. [arXiv本文関連節](https://arxiv.org/abs/2302.02187) §3–4, §6.2–6.3 Table3。Gemini v3全文、ChatGPT関連節確認|採用・理論。RAIR/RSRを直接適用しない|
|A2-L15|Geminiは抄録、ChatGPT前回Springer関連本文確認|採用・制御方式の理論。実証とは区別|
|A2-L16|Zhou, Roy, Gupta, Weitekamp & MacLellan (2026), CHI 2026. [arXiv v3](https://arxiv.org/html/2510.05307) §5.1–5.2, §7.1。Gemini v4全文、ChatGPT v3関連節・出版社検索書誌。v4取得不可|限定採用。時間最小化・正しい状態確認の前提。成果精度への一般化不可|
|A2-L17|Zhang, Y., Hiekata, K., & Nakashima, T. (2026). [著者ページ](https://www.yichuanzhang.net/research/human-ai-collaboration-forecasting)・出版社検索抜粋。全文未確認|保留（概念的参考）。数値の確定引用不可|
|A2-L18|Lei, Z. (2026). Risk-aware Human Oversight in LLM-based Plan-then-execute Agentic Workflows. TU Delft修士論文、2026-08-12卒業、61人・4模擬日常課題。[公式書誌・抄録](https://resolver.tudelft.nl/uuid:100db6f9-c71a-4d29-add7-0e2fcadca828)を大学リポジトリ検索結果で確認。PDF本文取得不可、個別課題不明、再配布制限、ライセンス情報なし|最接近研究として抄録範囲で限定採用。新規UI比較であり、本研究はHe公開ログの二次分析。全文未確認につき分析の重複可能性は留保|
|A2-L04|Gemini v4全文と報告、ChatGPT前回確認範囲維持|採用候補、Best Paper未確認|
原本Drive保存未実施。A2-L18は再配布制限のため公開共有フォルダへの追加を行わない。

---

## 2026-11-29｜研究A-2 文献台帳（現行、候補18件）

Gemini STEP-02-GEMINI-01の13件をA2-L01〜13、ChatGPTの追加重点候補5件をA2-L14〜18として旧教育文献IDから分離。これは候補の登録であり全件本文確認・採用ではない。Geminiの確認範囲は[研究Ⅰ監査](../docs/agent-oversight-step02-round01-2026-11-29.md)に記録。以下の確認範囲はChatGPTの今回の確認。原本のDrive保存は全件未実施（利用許諾・共有権限を確認してから実行）。旧教育AI研究の台帳は下記に保持。
|ID|Gemini ID|資料|URL / DOI|出版状況|ChatGPT確認範囲|用途・限界|関連度|信頼性の判断根拠|判定|
|---|---|---|---|---|---|---|---|---|---|
|A2-L01|L01|He, Demartini & Gadiraju (2025), Plan-Then-Execute|[原典](https://arxiv.org/html/2502.01390v1) / 10.1145/3706598.3713218|CHI 2025|本文|§5.2.2–5.3.3、Table 4–8。品質低下除外比較と品質・信頼・成果の相関は既出。235/717失敗記載確認。|高|中核（当該実験の範囲）|採用|
|A2-L02|L02|Sterz et al. (2024), On the Quest for Effectiveness in Human Oversight|[原典](https://arxiv.org/html/2404.04059v2) / 10.1145/3630106.3659051|FAccT 2024（Gemini報告）|本文§3.1|介入権限・認識的アクセス・自己制御・適切な意図の4条件。理論整理であり介入実験ではない。|高|理論|採用|
|A2-L03|L03|Epperson et al. (2025), Interactive Debugging and Steering of Multi-Agent AI Systems|[原典](https://arxiv.org/html/2503.02068) / 10.1145/3706598.3713581|CHI 2025（Gemini報告）|HTML取得、概要・§6導入|開発者5人インタビュー、14人の利用者研究。過去メッセージ編集・リセット。実世界の副作用の巻戻しを実証したとはしない。|中|実証・限定|採用候補|
|A2-L04|L04|Feng et al. (2026), Cocoa: Co-Planning and Co-Execution with AI Agents|[原典](https://arxiv.org/html/2412.10999) / 10.1145/3772318.3791673|CHI 2026（大学書誌確認）|HTML取得、§4–6関連箇所|16人ラボ研究、計画・実行の反復。使いやすさ差は非有意。安全性・精度改善の証明ではない。Best Paper表記は未確認。|高|実証・限定|採用候補|
|A2-L05|L05|Mou et al. (2026), ToolSafe|[原典](https://aclanthology.org/2026.findings-acl.1850/) / 10.18653/v1/2026.findings-acl.1850|ACL Findings 2026（出版元確認）|抄録・書誌|攻撃下の有害ツール呼出し平均65%減。人間監督の効果ではない。本文未精査。|中|抄録のみ|保留|
|A2-L06|L06|Chen et al. (2026), Comparing Human Oversight Strategies for Computer-Use Agents|[原典](https://arxiv.org/html/2604.04918v2) / 10.48550/arXiv.2604.04918|プレプリント（報告）|v2取得失敗|Geminiは§5.2・Table3–4と29/138を報告。今回独立本文確認不可。|高|未確認|保留|
|A2-L07|L07|Grunde-McLaughlin et al. (2026), Overseeing Agents Without Constant Oversight|[原典](https://arxiv.org/html/2602.16844v1) / 10.48550/arXiv.2602.16844|プレプリント|本文§5.3.2・Table3|正誤判断の改善小(g=.18)、誤りを正しいと判定したケースの確信度差g=.85、CI [.01,1.88]。過信の因果一般化不可。|高|探索的実証|採用（限定）|
|A2-L08|L08|Mitchell, Ghosh & Passi (2026), AI Agents Push Humans Out of the Loop|[原典](https://arxiv.org/html/2608.23642v3) / 10.48550/arXiv.2608.23642|プレプリント／position paper（報告）|取得失敗|Gemini報告の承認疲労・スキル低下は理論的論点。今回未確認。|高|未確認|保留|
|A2-L09|L09|Xia et al. (2026), Uncertainty Propagation in LLM-Based Systems|[原典](https://arxiv.org/html/2604.23505v1) / 10.48550/arXiv.2604.23505|プレプリント|HTML目次・枠組み|不確実性伝播と実行正誤遷移は異なる概念。P3の空白主張の詳細は保留。|中|理論・部分|保留|
|A2-L10|L10|Sun et al. (2026), TRIAD|[原典](https://arxiv.org/html/2606.05805v1) / 10.48550/arXiv.2606.05805|プレプリント（報告）|404|Gemini報告のASR/TSR数値は独立未確認。|中|未確認|保留|
|A2-L11|L11|Dantas et al. (2026), Toward Safe LLM Agents|[原典](https://arxiv.org/abs/2608.14590) / 10.48550/arXiv.2608.14590|プレプリント（報告）|取得失敗|38研究・65.37%等の数値は今回未確認。査読中という状態も未確認。|中|未確認|保留|
|A2-L12|L12|Mozannar et al. (2025), Magentic-UI|[原典](https://arxiv.org/html/2507.22358v1) / 10.48550/arXiv.2507.22358|技術報告|HTML目次・§3–4概要|共同計画・協調実行・中断・最終検証の設計。実証効果は未精査。|高|設計・部分|保留|
|A2-L13|L13|EU Regulation 2024/1689 Article 14|[原典](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14) / CELEX 32024R1689|法令|欧州委員会公式ページ・EUR-Lex検索結果|高リスクAIシステムに対象限定。一般のAIエージェントすべてへの義務ではない。Sterzの法案分析と成立法を区別。|背景|公的規範|採用（背景）|
|A2-L14|追加|Schemmer et al. (2023), Appropriate Reliance on AI Advice|[原典](https://doi.org/10.1145/3581641.3584066) / 10.1145/3581641.3584066|IUI 2023（大学・ACM書誌）|抄録|正しいAI助言の受容・誤助言の拒否という既存概念。4分類自体は新規性にしない。|高|抄録のみ|優先精査|
|A2-L15|追加|Nguyen, Nguyen, O’Sullivan & Nguyen (2026), On Controllability in Agentic AI: A Survey|[原典](https://link.springer.com/article/10.1007/s11023-026-09783-y) / 10.1007/s11023-026-09783-y|Minds and Machines 36,29（受理・公開日確認）|本文§3.4–3.5・結論・書誌|制約・ガードレール、適応制御、AI監督、人間監督を比較。人間監督の存在と有効性を区別。|高|査読レビュー|採用|
|A2-L16|追加|Zhou et al. (2026), When Should Users Check? Modeling Confirmation Frequency in Multi-Step Agentic AI Tasks|[原典](https://doi.org/10.1145/3772318.3790655) / 10.1145/3772318.3790655|CHI 2026（ACM検索書誌）|検索抜粋、DOI取得403|確認・診断・修正・再実行、確認頻度と回復負担。本文要精査。|高|抄録・抜粋|優先精査|
|A2-L17|追加|Calibrated Intervention in Human–AI Collaborative Forecasting (2026)|[原典](https://www.tandfonline.com/doi/full/10.1080/10447318.2026.2685232) / 10.1080/10447318.2026.2685232|雑誌論文候補|検索抜粋、DOI取得403|修正方向・強度と成果の関係。非エージェント予測課題。著者・本文未照合。|高|抜粋のみ|優先精査|
|A2-L18|追加|Risk-aware Human Oversight in LLM-based Plan-then-execute Agentic Workflows|[原典](https://repository.tudelft.nl/record/uuid%3A100db6f9-c71a-4d29-add7-0e2fcadca828) / TU Delft repository UUID 100db6f9-c71a-4d29-add7-0e2fcadca828|学位論文候補（査読論文でない）|リポジトリ検索抜粋、本文取得失敗|PLAN/ACTION/OUTPUT監督、適切な依存・修正と成果を扱う近接研究。著者・提出日・実験と指標の全文照合を優先。|非常に高|抜粋のみ|最優先精査|

検索・除外・主張の修正：[監査記録](../docs/agent-oversight-step02-round01-2026-11-29.md)。候補段階の書誌は出版社版・DOI・著者を確認して確定する。原本確認前の数値を本文の確定根拠としない。

---

## 査読後監査の現行補足（2026-10-16）

登録24件／A20・B3・C1を維持。代表分析区分はM1=2、M2=4、Q=4、I=6、B=7、X=1（24件）。**L-009別題作文、L-029知識を手続分離S1としてM2補助比較へ**。両文献の支援中／SRL成果は別行でQにも使用。AI禁止明文がないことだけで成果を分析対象外としないが、外部AI全面禁止も推定で断定しない。C-001 Kreijkesは別枠M2候補、既にDrive `main.pdf` に存在。正式登録・M1拡張は未確定。[査読後の初回原典監査](gemini-source-audit-2026-10-16.md)にページ、数値、分類理由、未確認事項と参考文献26項目の照合を記録。以下の旧件数・確認状態は日付別履歴。

## 現在の登録状態（2026-10-16追加調査後）

登録24件、A20/B3/C1、分析本文確認21（旧16＋新5）。以下の19件一覧は既存登録を保持し、追加5件は末尾の表を参照。N-001/002は保存保留で登録件数外。[原本照合](drive-audit-2026-10-16.md)、[検索ログ](search-log-2026-10-16.md)、[追加比較](../docs/evidence-synthesis-2026-10-16.md)。L-014の原文テキスト取得を、研究精読・採用復活に数えない。


### 文献追加前の履歴（2026-10-16以前の記録）

文献原本の保存先（2026-10-16以降）：[Google Drive「ゼミ（卒論）」](../docs/source-storage.md)。**追加調査開始時**は29PDFと19登録文献。**最新は31PDF／登録24件**で、PDFと文献IDの書誌照合は[原本監査](drive-audit-2026-10-16.md)に記録済み。未確認なのはファイル版の完全な同一性、旧iCloudや下位階層も含めた全原本の網羅照合など。旧iCloudからの移行はしていない。次の段落・表の19件／16本文は**2026-10-14時点の履歴一覧**であり、文書冒頭の24件／21本文が現行値。

最終学術評価：2026-10-14 ／ 登録19件、本文16件（研究・理論14＋政策2）、本文未確認2件、撤回原論文未確認1件。A15／B3／C1。初回公開文献調査でL-001から採番した体系を維持（別ローカル台帳との統合は未完了）。研究テーマは本人提示を検索基準とし、正式承認未確認。

| ID | 判定／状態 | 書誌（詳細MD） | 確認範囲 | 関連度 | 信頼性 | 対象・方法・用途 | 次に行う確認 |
|---|---|---|---|---|---|---|---|
| L-001 | A／使える | [Generative AI without guardrails can harm learning: Evidence from high school mathematics (2025)](../sources/usable/L-001-bastani-guardrails.md) | 本文確認済み | 高 | 高（当該短期介入の因果推定） | 学習効果・依存・ヒント。方法・知見・限界・引用箇所は詳細MD | 正確なユニーク生徒数・補足資料の全監査、教師入力の工数。2025年訂正は著者所属の訂正であることを別途確認した。 |
| L-002 | B／保留 | [The impact of GenAI on learning outcomes: A systematic review and meta-analysis of experimental studies (2025)](../sources/pending/L-002-han-meta-analysis.md) | 出版社抄録まで確認／本文未確認 | 高 | 未判定（方法・収録研究の本文監査待ち） | 68研究・337効果量は抄録報告。詳細MD参照 | 本文・効果量依存、品質、AIなし評価、収録リスト・出版バイアスを監査 |
| L-003 | B／保留（評価補完） | [A Systematic Review of Generative AI in K–12: Mapping Goals, Activities, Roles, and Outcomes via the 3P Model (2025)](../sources/pending/L-003-lin-tan-k12.md) | 掲載版本文確認済み | 高 | 中～低（選別件数・質評価に留保） | 3P/CIMOによる84研究の分類。効果統合ではない | フロー図の算術は再監査で一致と判明、残る本文記載との不一致・研究別MMAT、現行HTMLとの版差・撤回資料の引用/包含を監査 |
| L-004 | A／使える | [Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise (2024)](../sources/usable/L-004-tutor-copilot.md) | 本文確認済み（v2） | 高 | 中（事前登録RCT、プレプリント） | 教師・AI協働・問いかけ。方法・知見・限界・引用箇所は詳細MD | 出版・採択状況の再確認、版間の人数差、年度末分析の欠測・精度。 |
| L-005 | A／使える | [A Large Scale Randomized Control Trial Showing LLM Generated Feedback Helps Low-Knowledge Middle School Math Students with Short-Term Learning (2026)](../sources/usable/L-005-worden-feedback-rct.md) | 本文確認済み（著者公開採択稿） | 高 | 中（RCT、人数表記等に要確認） | 理解度・フィードバック・RCT。方法・知見・限界・引用箇所は詳細MD | Crossrefの姓Ivan Lim／採択稿のWen-Chiang Ivan Lim／著者サイトのLimが不一致。正式APAの姓名分割、最終版人数と表記を照合する。 |
| L-006 | B／保留 | [Effects of integrating generative AI, teacher, and peer feedback on Middle school students’ attitudes, writing proficiency, and peer-assessment scoring ability: a quasi-experimental study (2026)](../sources/pending/L-006-huang-integrated-feedback.md) | 所属大学抄録再確認／本文未確認 | 高 | 未判定（準実験の詳細未確認） | 66人・6週、教師＋ピアへのAI追加。抄録のみ | 本文・割付・事前差・採点・独立評価・最終巻号を確認 |
| L-007 | A／使える | [誤りを含む生成AIの回答に批判的思考を働かせる教材を用いた高校数学の実践と評価 (2025)](../sources/usable/L-007-nachi-critical-thinking.md) | 本文確認済み | 高 | 中～低（小標本、対照なし） | 日本の高校・誤情報・批判的思考。方法・知見・限界・引用箇所は詳細MD | 査読運用の明示、自由度・p値・効果量の表記を著者／訂正で確認。候補の「那知」は原典の「名知」に訂正。 |
| L-008 | A／使える | [AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting (2025)](../sources/usable/L-008-kestin-ai-tutoring.md) | 本文確認済み | 高 | 高（対象内の短期比較）、K–12への一般化は限定 | 学習効果・足場かけ。方法・知見・限界・引用箇所は詳細MD | K–12再現、長期保持、場所・動画等の成分の分離、天井効果の感度。 |
| L-009 | A／暫定使用候補 | [Using LLMs to bring evidence-based feedback into the classroom: AI-generated feedback increases secondary students’ text revision, motivation, and positive emotions (2024)](../sources/usable/L-009-meyer-writing-feedback.md) | 公開掲載版本文確認済み | 高 | 中（無作為化・除外と表の疑義） | 英語作文修正の利益、別題非有意 | 93人除外、動機表の平均と係数の方向不整合、FB品質・AI禁止条件を監査 |
| L-010 | A／使える | [Generative AI use in K-12 education: a systematic review (2025)](../sources/usable/L-010-alfarwan-k12-review.md) | 本文確認済み | 高 | 中（検索・選別の監査課題あり） | K–12レビュー・研究方法。方法・知見・限界・引用箇所は詳細MD | 品質評価の詳細、選別過程と検索式の再現、児童生徒だけのサブセット。 |
| L-011 | A／使える | [The Power of Feedback (2007)](../sources/usable/L-011-hattie-feedback.md) | 本文確認済み（大学公開の掲載PDF） | 中～高 | 中～高（概念枠組み）、GenAIの因果効果は対象外 | 基礎理論・フィードバック。方法・知見・限界・引用箇所は詳細MD | GenAIでの最適な量・タイミング・理解度ごとの使い分けは別途検証。 |
| L-012 | A／使える | [初等中等教育段階における生成AIの利活用に関するガイドライン（Ver. 2.0） (2024)](../sources/usable/L-012-mext-guideline.md) | 本文確認済み | 高 | 高（政策原典）、実証的学習効果は対象外 | 日本の制度・教師責任・リテラシー。方法・知見・限界・引用箇所は詳細MD | 大学・ゼミ倫理要件と学校の同意、サービスの最新規約は別途確認。 |
| L-013 | A／暫定使用候補 | [Guidance for generative AI in education and research (2023)](../sources/usable/L-013-unesco-guidance.md) | 政策冊子本文確認済み | 中～高 | 高（政策原典、効果実証ではない） | 人間主体性、教師・共同設計、年齢と倫理検証 | 導入時の最新通知と日本の学校規程を別途照合 |
| L-014 | C／使えない（撤回） | [The effect of ChatGPT on students’ learning performance, learning perception, and higher-order thinking: insights from a meta-analysis (2025)](../sources/not-usable/L-014-wang-fan-retracted.md) | 原論文は書誌のみ／撤回通知本文確認済み | 高 | 低（撤回済み、実証根拠に不採用） | メタ分析・撤回管理。方法・知見・限界・引用箇所は詳細MD | 原論文の効果量再利用は不要。将来再登録時も撤回ステータスを維持。 |
| L-015 | A／暫定使用候補 | [ChatGPT-generated help produces learning gains equivalent to human tutor-authored help on mathematics skills (2024)](../sources/usable/L-015-pardos-math-help.md) | 掲載版本文確認済み | 高（成人から学校への間接根拠） | 中（RCT、同一3問・短期） | 数学の検証済み解法例、成人274人 | テスト時外部AI禁止、遅延・別問転移、同等性を未確立とする |
| L-016 | A／暫定使用候補 | [Empowering ChatGPT with guidance mechanism in blended learning: effect of self-regulated learning, higher-order thinking skills, and knowledge construction (2024)](../sources/usable/L-016-lee-guidance-chatgpt.md) | 掲載版本文確認済み | 高（大学から学校への間接根拠） | 中～低（記述と測定の留保） | GCLA対通常AI、61人化学、自力案＋ログ | 動機説明と表、遅延日程、事後共変量、禁止条件を監査 |
| L-017 | A／暫定使用候補 | [Studying the effect of AI Code Generators on Supporting Novice Learners in Introductory Programming (2023)](../sources/usable/L-017-kazemitabaar-code-novices.md) | 大学公開稿本文確認済み | 高 | 中（無作為化、脱落・評価選別） | 10–17歳69完遂、コード生成後修正、AIなし1週保持 | 脱落21人、到達依存の課題除外、高群探索、正式論文番号を照合 |
| L-018 | A／暫定使用候補 | [Beware of metacognitive laziness: Effects of generative artificial intelligence on learning motivation, processes, and performance (2025)](../sources/usable/L-018-fan-metacognitive-laziness.md) | 公開online-first稿本文確認済み | 高（大学から学校への間接根拠） | 中（過程ログ、測定・人数の留保） | 大学117人、4群、修正と知識・転移の分離 | Table2群人数、採点盲検、独立評価制約、メタ認知指標・最終号を監査 |
| L-019 | A／暫定使用候補 | [Cognitive ease at a cost: LLMs reduce mental effort but compromise depth in student scientific inquiry (2024)](../sources/usable/L-019-stadler-cognitive-ease.md) | DNB掲載版本文確認済み | 高（大学から学校への間接根拠） | 中（事後知識調整に留保） | 大学91人、GPT対Google、参照なし根拠 | 介入後共変量の感度、未調整値、尺度・過程・学校再現を確認 |

全19件の比較・評価表は[横断レビュー](../docs/literature-review.md#2-19件の評価一覧)にある。情報を二重の正本として更新しない。

## 未処理の資料群（文献ID未採番）

- 2023年度ゼミ推薦卒業論文集：個別の論文情報と利用可否を確認する
- 2024年度ゼミ推薦卒業論文集：同上
- 2025年度ゼミ推薦卒業論文集：同上
- iCloud「卒論」フォルダ：実ファイルの一覧と分類先を確認する

これらを精査済みとしない。収録論文ごとに「研究設計の参考」と「自分の研究テーマの直接的な先行研究」を区別する。

## 確認日と件数の解釈

2026-10-12の本文8件は既存記録を継承。2026-10-14にL-003/009/013/015〜019を補完。[原典監査](full-text-audit-2026-10-14.md)。Aは15件の暫定使用候補、本文確認済みBはL-003、本文未確認BはL-002/006。CはL-014。登録IDは今回の19件で固定し、ローカル旧台帳の別文献IDと混合しない。iCloud全資料の重複・ID統合は別残課題。

## 2026-10-16 追加登録（IDの空きを詰めない）

|ID|分類・確認|文献と詳細|適用・留保|
|---|---|---|---|
|L-020|A／本文関連節確認・限定使用候補|[Lin et al. (2025)：小5の誤り分析](../sources/usable/L-020-lin-error-analysis.md)|小学校・間接／全体群間p=.069|
|L-024|A／本文関連節確認・限定使用候補|[Yang et al. (2025)：高校プログラミング](../sources/usable/L-024-yang-programming.md)|直接／成績の負の群間差・AI禁止不明|
|L-027|A／本文関連節確認・限定使用候補|[Jang et al. (2024)：高校作文prompt足場かけ](../sources/usable/L-027-jang-prompt-scaffolding.md)|直接／AIなし直後作文・複合支援|
|L-029|A／本文関連節確認・限定使用候補|[Fütterer et al. (2026)：Grades7–9 SRL](../sources/usable/L-029-fuetterer-srl.md)|直接／知識・方略非有意、35%脱落|
|L-030|A／本文関連節確認・限定使用候補|[Pan & Carpenter (2023)：pretestingレビュー](../sources/usable/L-030-pan-pretesting.md)|基礎理論・間接／GenAI効果実証ではない|
