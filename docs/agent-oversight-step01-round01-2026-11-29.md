# STEP 1 共同研究報告 001（2026-11-29）
関連：[協働ルール](ai-collaboration-protocol-2026-11-29.md)／[引継ぎ](agent-oversight-pivot-2026-11-29.md)／[前回監査](agent-oversight-feasibility-audit-2026-11-29.md)／[指導方針](supervisor-research-approach-2026-11-19.md)。研究Aのみ。旧研究は変更しない。
## 話者別の発言・判断
- Gemini（報告ID STEP-01-GEMINI-01、19:15 JST、本人転送）：4TUデータのCC BY 4.0をMeta4Cat、コードのCC BY 4.0をRSDで確認したとの報告。正式配布元・GitHub内コード・CSV実体および卒論Repo資料は取得不能。原著Table 4/5との重複に同意、介入による修正・残存・新規誤り・維持と後続工程の分解を提案。原著仕様に基づくファイル/変数の推定は実測ではない。Aフルは破綻リスクが高くA-2のみ条件付き検討、未解決ならB（旧教育研究への復帰）を推奨。ChatGPTに工数・指導教員方針の共有、本人にCSV・内部資料添付を要望。
- ChatGPT：過去提供ファイルをLibraryから回収しローカルPythonで構造検査とTask 6の予備分析を実行（下記）。本人の再添付不要。RSDのLicense欄CC-BY-4.0は独立確認。Meta4Cat・版付きDOIの直接取得は失敗、データそのものの適用範囲は未独立確認、著者のデータ利用許諾と倫理審査・個人情報は別。ライセンスだけで学内倫理クリアとは言わない。GitHub上の卒論RepoはAGENTS上Publicであり、Geminiのアクセス失敗を非公開の証拠にしない。
- 合意：表4/5比較は新規性ではない。実データの検証を優先し、単なる伝播の記述で独自性を主張しない。テーマ・RQは正式確定しない。
- 相違：Geminiはフル構成不可を強く推奨。ChatGPTはフル採用に賛成したのではなく、データ予備分析が可能になったため即断しない。研究IIIの実施は独立した価値・公正比較・工数に依存。
- 修正：無介入・誤値残存は心理的見逃しと同一でない。人間の行動後に誤値が生じても人間の認知や因果を断定しない。原著はTask6の連鎖を既に例示、独自性は定量的な介入遷移の分解と限界の検証に置く候補。XiaのP3は伝達された不確実性の受容に関する概念であり、今回の誤値遷移と同一ではない。Chen v1要旨の結果は問題行動の発生/可視化と実行時介入成功の区別であり、事前承認が監視を阻害する因果機構までは断定しない（v2取得不可）。
- 指導方針：本人共有の指導教員の考え方は目的→中心RQ→副次RQ/仮説、原則一問い一検証章と答え、限界・再現性。独自比較実験必須との明記なし。教員の個別承認未確認。
## 参照資料台帳（Geminiの報告を整理、ChatGPTの確認範囲を分離）
|ID|資料/URL|Geminiの確認・報告した知見|ChatGPT今回確認|
|---|---|---|---|
|G01|He, Demartini & Gadiraju 2025, [Plan-Then-Execute](https://arxiv.org/html/2502.01390v1), DOI 10.1145/3706598.3713218|全文・表1-9・付録A。4条件・6課題、計画悪化、表4/5、完全計画717件中失敗235件|HTML §5.3.3・付録A Task6を確認。原著の失敗分類と連鎖例既出|
|G02|He et al. 2025 [原著Repo](https://github.com/RichardHGL/CHI2025_Plan-then-Execute_LLMAgent), [Research Software Directory](https://research-software-directory.org/software/4tu-chi2025-plan-then-execute-llmagent)|README概要・RSDメタデータCC-BY-4.0。内部コード未取得|RSD License欄確認。原著util.py、calc_measure_action_seq.py、ground_truth.jsonを取得し関連関数/イベント・正解値を確認。LICENSE原文は前回404|
|G03|He et al. 2025 [Meta4Cat](https://meta4cat.fokus.fraunhofer.de/datasets/doi-10-4121-d34aa48b-9722-4ad4-b108-a62878c1feca-v1?locale=en), DOI 10.4121/D34AA48B-9722-4AD4-B108-A62878C1FECA.V1|メタデータで4TU/CC BY 4.0/2025-02-06、CSV未取得|Meta4Cat/DOI直接取得失敗。RSDで補助確認。ライセンス適用範囲未確定|
|G04|Chen et al. 2026 [Comparing Human Oversight Strategies for Computer-Use Agents](https://arxiv.org/abs/2604.04918)|要旨、48名・192セッション、監督方式と介入失敗|v1要旨を確認、v2未取得。問題行動発生と介入成功を区別|
|G05|Mitchell, Ghosh, Passi 2026 [AI Agents Push Humans Out of the Loop](https://arxiv.org/html/2608.23642v3)|全文、承認疲労・自動化バイアス・技能低下の理論整理と対策|未独立確認|
|G06|Xia et al. 2026 [Uncertainty Propagation in LLM-Based Systems](https://arxiv.org/html/2604.23505v1)|全文、P1/P2/P3、P3研究の薄さ|要旨・分類・§4.1 P3の記述を確認。概念研究と今回データを混同しない|
|G07|Anonymous 2026 [The Irreversibility Threshold](https://openreview.net/forum?id=vpkPCCferA)|要旨・査読コメント、線形モデルと仮定の問題、未査読候補|未独立確認|
|G08|Dantas et al. 2026 [Toward Safe LLM Agents](https://arxiv.org/abs/2608.14590)|要旨、38研究レビュー、全体保証の限界|未独立確認|
|G09|Sun et al. 2026 [TRIAD](https://arxiv.org/html/2606.05805v1)|全文、Proceed/Update/Refuse、敵対的攻撃へのガードレール|未独立確認|
|G10|Mou et al. 2026 [ToolSafe](https://arxiv.org/abs/2601.10156)|要旨・検索概要、ツール実行前検証とフィードバック|未独立確認|
|G11|Grunde-McLaughlin et al. 2026 [Overseeing Agents Without Constant Oversight](https://arxiv.org/abs/2602.16844)|要旨、トレースUIと誤り発見時間、正答率の限界|未独立確認|
|G12|[AgentDebug](https://openreview.net/forum?id=PFR4E8583W)|Geminiはwithdrawn・評価者一致率の懸念から主要根拠不採用|未独立確認、取り下げのみで知見を否定しない|
|G13|本Repoの協働・引継ぎ・監査・指導方針等|取得不能|本チャットの既読資料、指導方針は本人共有記録|
検索日11/29。ChatGPTの追加検索語は DOI文字列 + CC-BY、User Interaction Dataset for CHI 2025 license 4TU。無関係な検索結果は不採用。Geminiの検索式は報告に無く未取得。その他G05/G07–G12の書誌、版、査読状況、報告内容を採用前に原典照合する。文献原本のDrive保存は未実施。
## ChatGPT実行済み：入力・方法・出力
以前の本人提供CSV形式テキストをLibraryから回収し非公開ローカル環境で処理。ファイルサイズ11843658、SHA256 cdd83a38715af144bcbe629a472dfd042af21a60b4e24d2545d87e10400107f4、Git blob SHA1 19a67d75af5b796f7c04c347d65c1a093d94f62e。原著公開元メタデータ11843666 bytes / 106070b00557a62a026467d3d967258c9d91c53cと不一致。8バイト差の原因未解決。直接raw.githubusercontent.comからローカル取得はDNS失敗。個票非公開。コード：[step01_log_pilot.py](../analysis/agent-oversight/step01_log_pilot.py)（Python標準ライブラリ）。原著 ground_truth.json test-675で正解route-2、操作名select_itinerary/hotel_suggestionを確認。本文付録Aではbook_hotelと表記されるためコードの正解定義を優先。原著util.py L288-380の代表列処理は未再実行。原著ACC_e再現ではない。
実行コマンド：python step01_log_pilot.py <本人提供CSV形式テキスト>。
- 全6781行、列user_id/task_id/feedback_type/user_feedback/created_time、全行5列。
- 6対象課題4428行、248人×6=1488キー。action1488、conversation1488、planning726、plan726。各種類内キー重複0、actionの直積欠損0。action/planning/conversation JSON解析エラー各0、planはJSONを期待しない。
- actionイベント: action_prediction 5235, execute_action 5138, Proceed 4693, Next Step 3493, Specify Action 445, user message 254, attention_check 249, show_potential_actions 216, Feedback after execution 163, Feedback before execution 91。planning: delete394, add183, split126, show_potential_actions356, action_prediction10, Proceed10, execute_action10, Next Step9。原著のイベント数との整合は有力な構造上の確認だがバイト同一性を証明しない。
- Task6 / test-675：248課題。手動指定98イベント中、直前prediction・直後execute_actionで提案toolが対象の候補58件。同じtool名と双方有効なroute値が記録された28件（24人）：正→正2、正→誤1、誤→正9、誤→誤16。その他70件はこの狭い判定の対象外（別ツール・非隣接・不一致等）。明示行動の前後の値の変化であって心理的見逃しや人間による原因の特定ではない。誤→誤は同じ誤値と異なる誤値を未分離。
- 同一課題で対象2操作が各1回明示実行、正順・有効値に限定138件：両正25、同じ誤route112、異なる誤route1。欠落/複数101、順序/値不適合9。その他の分類0。後続の同一誤値は共起であり因果的伝播の証明ではない。原著でTask6の誤値継承例は既出。除外110件による選択バイアス、反復測定、他課題との違い、条件別未結合を明記。
- 原著H3/H4と717件の失敗235件再現は未実施、過去の233件差も未解決。予備分類のコード・定義は探索的で事後設定。独立した検証を行うまで卒論の主要推定として扱わない。
## 次の作業と採否
本人のCSV/内部資料再送は不要。学内の公開匿名データ二次分析について指導教員へ事前確認は要する。Geminiに主担当から上記の集計と定義を共有し、(1) 正誤遷移・除外・観測可能性の批判、(2) Chen/Xia/原著との差分と検証可能な副次RQ、(3) 研究IIIを必須とせずA-2の成立条件を依頼。ChatGPTは原著の代表操作列・ACC_eの実再現、割付・計画品質結合、ログ版照合を担当。研究Aの正式採用は保留。21日でフル構成を当然可能とみなさず、分析・執筆・指導確認の余裕を優先。11/29判断、12/20 23:59提出を維持。本人の決定なしに旧稿を変更しない。
