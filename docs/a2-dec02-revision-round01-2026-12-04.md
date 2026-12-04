# 共同研究報告015｜12/2修正方針・第1回統合検討（2026-12-04 JST）

## 位置づけ
本人指示：ゲーデルの不完全性定理の引用は必須。ChatGPT・Gemini双方が独立して研究・批判を行い、本人が回答を転送する。研究A-2、既存データ、新規実験なし、サブRQ二つの方向を維持。正式な研究計画、本文、タスクの置換は未実施。政策案は未確定。Geminiの第1回回答を本人から受領（生ログは本公開Repoへ転載しない）。参照：[12/2引継ぎ](thesis-status-2026-12-02.md)、[教授指摘](supervisor-feedback-2026-12-02.md)、[共同研究手順](ai-collaboration-protocol-2026-11-29.md)、[回帰監査013](a2-draft3-regression-audit-2026-11-30.md)、[第2稿](a2-draft2-manuscript-2026-11-29.md)、既存step03_audit.py/review_draft2_windows.mjs。

## Geminiの主張と採否
- 二段階診断（計画/実行）＋文献設計原則→政策提案、探索的二次分析として事後仮説を明記：採用方向。ゼミの仮説形式は検討命題として維持候補。因果を示す表現「低下する」「分ける要因」は関連・特徴差に変更候補。
- ゲーデル原著書誌と理論背景：必須。単一形式体系の内部証明限界をAI誤りの証明・外部監督の有効性と同一視しない。チューリング/Riceは任意、適用条件と目的が明確な場合のみ。
- 14文献候補：Green, Chan, Greenblatt, Bainbridge, Parasuraman et al., Parasuraman & Manzey, Goddard et al., Reason, Knight & Leveson, Raji et al., NIST RMF, Enqvist, Endsley, Burns。Geminiの本文確認は一部に限られ、全採用しない。研究対象との差を再確認する。
- SRQ1統制：UPのみ726試行（121人）、初期品質別、課題固定効果、AE/UE、参加者クラスタSE実装済み。APを共変量として混ぜない。課題除外の追加検討を実行（下記）。交互作用は任意、疎セル・推定不能を考慮。
- SRQ2の105区間（E-C,E-E,C-E）への絞り込みはC-C比較を失うため不採用。全528区間の観測可能性を確認し、初期状態別、直接操作指定とテキスト介入を区別。Fisher検定は反復・選択を無視すると独立性が成立しない。試行内・参加者内反復、課題別偏りを記述。判定不能は照合規則上の限界であり、実システムの欠陥と直結させない。
- 政策C（技術＋制度）は候補。観測データから問題の診断、先行研究から設計原則、制度・技術案の効果は未検証。AIの確信度を安全性の保証としない。人間/AI/規則の役割の異質性を考慮。
- Geminiは正本・原CSV未取得、計算未実行と報告。今回のChatGPT実行結果を次回共有する。原データ個票の再配布は行わず公式公開元を参照。

## SRQ1：課題除外の感度（新規実行）
第2稿表4-2の各課題×実行条件の成功数/試行数をPythonで入力し、両最終品質の観測がある層に限定、層の総試行数で加重した直接標準化。全体と一課題ずつ除外した結果（p0=最終不完全、p1=最終完全、%/pt）。
|初期|除外|n|p0|p1|差|
|---|---|---:|---:|---:|---:|
|完全|なし|363|12.42|67.69|55.28|
|完全|4|242|16.68|56.21|39.53|
|完全|5|242|5.04|52.00|46.96|
|完全|6|242|15.52|94.87|79.34|
|不完全|なし|303|36.08|52.79|16.71|
|不完全|1|182|59.43|33.52|-25.91|
|不完全|2|182|13.14|54.37|41.23|
|不完全|3|242|35.78|66.10|30.32|
計算式：sum(n_h*(success1_h/n1_h-success0_h/n0_h))/sum(n_h)。元セルは表4-2。初期完全群は符号維持、初期不完全群は課題1除外で符号反転。後者の一般化不可。除外後の母集団・重みは変わる。信頼区間の新規算出・回帰の再フィットではない。

## SRQ2：観測可能性パイロット（新規実行）
公開元 https://github.com/RichardHGL/CHI2025_Plan-then-Execute_LLMAgent 。userfeedback.csv blob 106070b00557a62a026467d3d967258c9d91c53c（取得文字列11843636文字）、ground_truth.json blob da2ea91cfc2a7561d5a62ef7223c69bb78f2726e（8807文字）。blobは公開ツリーの識別子で今回独立バイトハッシュ未計算。Code Mode JSで原テキスト取得・解析、[CLI移植コード](../analysis/agent-oversight/srq2_event_availability.mjs) は未直接実行。原データ非転載。
CSV列 user_id,task_id,feedback_type,user_feedback,created_time。action_prediction: message,mode,tool_input,tool_name; execute_action: tool_input,tool_name; user message: message; Specify Action/Feedback before/after execution のイベントパラメータは空。操作指定の主体・実行帰属はインターフェース実装と照合が必要。対象6課題のaction行1488、一意1488。自由記述イベント254件。既存定義で311試行528窓、拡張178/40/53/12/245、厳格58/17/27/3/423を再現。
|拡張分類|窓|非空user messageと後続predictionあり|うちSpecify Actionなし|Specify Actionあり（全窓）|
|---|---:|---:|---:|---:|
|C-C|178|75|50|128|
|E-C|40|18|12|28|
|E-E|53|13|9|44|
|C-E|12|3|0|12|
|unknown|245|77|33|212|
|計|528|186|104|424|
すべてのuser messageあり窓で後続predictionあり。判定可能窓で非空メッセージ109（うち直接指定なし71）。正→誤は12窓全て直接指定イベントを含むが、原因・主体は未確定。E-Cの自由記述18/40=45.0%、E-E13/53=24.5%。課題6への偏り（E-C31/40、E-E38/53）、非ランダム選択、反復、分類不能のため効果推論不可。自由記述の意味分類、指示適合、手動指定の帰属、独立コーダー一致、参加者クラスタ推定は未実施。次回は窓単位とメッセージ→次提案単位を区別し、初期状態別に比較、C-C対照も保持する。定義と盲検規約を固定する。

## 原典確認・独自追加文献
- Gödel, K. (1931). Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I. Monatshefte für Mathematik und Physik, 38, 173–198. https://doi.org/10.1007/BF01700692 。出版社書誌と原論文スキャンの冒頭、p187 Satz VI（ω無矛盾）、pp196–197 Satz XIを目視確認。スキャン https://commons.wikimedia.org/wiki/File:Über_formal_unentscheidbare_Sätze_der_Principia_Mathematica_und_verwandter_Systeme_I.pdf 。全証明の精読ではない。SEP https://plato.stanford.edu/entries/goedel-incompleteness/ を補助参照。原著引用は必須。数学的定理をAIの誤りや監督の有効性の証明に使わない。
- Reason (2000), https://doi.org/10.1136/bmj.320.7237.768 および Goddard et al. (2012), https://doi.org/10.1136/amiajnl-2011-000089 の書誌・概要確認。多層防御・自動化バイアスの候補。一般化には留保。
- NIST AI RMF 1.0 https://www.nist.gov/itl/ai-risk-management-framework （任意枠組み）、生成AI特化Profile https://doi.org/10.6028/NIST.AI.600-1 の書誌確認。
- 独自探索：Comparing Human Oversight Strategies for Computer-Use Agents (2026-04-06 preprint), https://arxiv.org/abs/2604.04918 。48人、監督戦略比較、計画型で問題操作への曝露減少と実行時介入成功の区別。抄録/HTML目次確認、近接研究として本文・新規性照合を優先。攻撃混在の設定と本研究の通常依頼を区別。
- OECD.AI Russo & Choi (2026-12-01), https://oecd.ai/en/wonk/governing-agentic-ai-early-findings-from-the-haip-2-0-reporting-framework 本文確認。31報告組織中26がエージェント開発/導入、うち18が緊急制御を報告。予防・検知・対応および開発者/導入者の分担を記述。自己選択・自己報告、全企業代表ではない、公式OECD見解ではないブログ。政策背景候補。既存提案の新規性を過大主張しない。
- 4TU一次配布ページ・DataCite APIは再アクセス不能。一次ライセンス・全入力バイト照合・旧CLI全再実行は未解決。原本Drive保存、台帳の正式採用、本文改訂は未実施。

## 次工程・Geminiへの依頼
今回の新規数値、元コードと正本（本人が必要ならテキストを転送）を共有し、①初期不完全群の脆弱性、②直接指定と再提案の区別・比較群、③盲検内容分類規約とデータ帰属、④近接2026研究と政策独自性を独立検証。本人による重要な方向性決定までは政策案を暫定とする。
