# STEP 2 共同研究報告 001（2026-11-29）
## 受領と判断
Gemini報告 STEP-02-GEMINI-01、20:20 JST、ユーザー提供テキスト、26,713 bytes、SHA256 2825da81f5760de6131b02506e7cf3f5f650284b8586b756a29618c1d555f3f9。研究A-2の正式採用は維持。ChatGPT主担当。研究Iの調査候補と暫定結論を監査し[文献台帳](../references/literature-matrix.md)に記録。
### Geminiの発言（要旨）
- TASK1：EU AI法14条、Sterzの4条件、Heの計画悪化、Grunde-McLaughlinのトレース検証、Chenの介入失敗、Mitchellの疲労等を社会課題の根拠とした。
- TASK2：非敵対的日常タスクの計画編集・実行介入、交互計画実行、デバッグ、事後検証と、敵対的リスク対策の自動ガードレール、形式検証を比較。
- TASK3：He Table3–6/8、§5.3.3、Appendix A、Chen §5.2と比較して条件平均、品質低下除外比較、品質と成果の関連、Task6の連鎖例は既出。個別試行の計画・実行遷移分解と成果・信頼との関連が独自性候補。
- TASK4：既存方式には非敵対的な日常タスクにおける介入前後の変化を定量分解する課題が残ると結論。研究II/IIIへ接続。査読済み文献を骨格にし、プレプリントを区別。ChatGPTへ追加分析・原本監査を要望。未確認：L03/04/05/11/12本文詳細、EUR-Lex原文、調整分析。
### ChatGPTの見解・修正
- EU法14条は高リスクAI限定。規範は社会的要請の根拠であり効果を測定した実証ではない。Sterzは理論的枠組みであり実証研究と混同しない。
- 分類は監督主体（人間／自動／混合）×段階（計画／実行前／中／後）×リスク（非敵対的／敵対的／混合）を別軸とする。対策を敵対性だけで二分しない。Nguyen 2026の査読レビューを追加し既存分類との関係を検討。
- He原著でTable8の品質と成果の相関、235/717失敗、計画品質低下除外の記載を確認。H2の方向だけを独自性にしない。Grunde-McLaughlin §5.3.2でg=.18と誤りを正と判定したケースの確信度g=.85を確認。確信度差を介入一般の過信増加と断定しない。Cocoaの非有意な使いやすさ差を安全性改善の証拠にしない。ToolSafeの65%減は攻撃下の有害ツール呼出し。人間の介入効果と区別。
- Schemmerの適切な依存、Zhouの確認頻度、予測修正研究、TU Delftの近接学位論文を発見。正誤の4分類自体は独自性としない。既存枠組みを日常的なPlan-then-Execute型エージェントの計画・実行ログに適用する個別試行の再分析を貢献候補とし、近接研究の本文照合を完了するまで独自性の確証を保留。実行遷移の判定不能を含め、全工程の正誤判定をしたと主張しない。自己選択・事後変数・評価の構造的重複は因果識別不能。
- Geminiの候補13件、ChatGPTの追加重点候補5件の全確認範囲・URL・採否は文献台帳A2-L01〜18。元のL01〜13は対応列で保持。本文未確認の数値は採用しない。
## 検索ログ（2026-11-29）
Gemini報告の検索先：Google Search経由arXiv、ACM関連ページ、ACL Anthology、OpenReview、EU AI Act条文、RSD、Meta4Cat、原典HTML。検索語：
1. LLM agent human oversight error propagation 2025 2026
2. AI agent cascading failure error propagation human-in-the-loop 2025 2026
3. LLM agent safety guardrails step-level verification rollback 2025 2026
4. "ToolSafe" "TS-Guard" Mou 2026 LLM agent
5. "On the Quest for Effectiveness in Human Oversight" Sterz 2024 FAccT DOI
6. "Interactive Debugging and Steering of Multi-Agent AI Systems" Epperson 2025 CHI DOI
7. "Cocoa: Co-Planning and Co-Execution with AI Agents" Feng 2026 CHI DOI
8. "Magentic-UI: Towards Human-in-the-Loop Agentic Systems" Mozannar 2025 arXiv
9. "EU AI Act" "Article 14" "Human oversight" official text EUR-Lex
検索結果総数・重複数・全スクリーニング集合は未報告。体系的レビュー完了とは扱わない。
ChatGPT検索先：Web検索、arXiv HTML、出版社、大学リポジトリ、欧州委員会。
実行検索語：
- EU AI Act article 14 high risk human oversight official European Commission article 14
- human AI agent intervention correction incorrect correct human oversight action transitions error correction planning execution appropriate reliance human AI 2025 2026
- human AI decision making appropriate reliance correct AI wrong AI human decision error correction Schemmer 2023 appropriate reliance Bansal Buçinca
- "Risk-aware Human Oversight in LLM-based Plan-then-execute Agentic Workflows" author thesis
- "When Should Users Check" "Confirmation Frequency" agentic AI authors
- "Calibrated Intervention in Human–AI Collaborative Forecasting" authors
- "Cocoa: Co-Planning and Co-Execution with AI Agents" CHI 2026 DOI
原典への直接アクセス・語句検索：台帳の各文献URL、He 235/decreased/correlation、Sterz causal power、Grunde 0.85、Cocoa 16 participants、AGDebugger 14 participants、Nguyen Authors、ToolSafe Abstract。EU公式EUR-Lex https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng はJavaScript確認で本文取得失敗、欧州委員会公式ページとEUR-Lex検索抜粋に代替。Chen v2, Mitchell v3, Dantasはcache miss、TRIADは404、近接学位論文本文はcache miss、ZhouとCalibrated Intervention DOIは403。取得できたHTMLの全行精読を主張しない。
### 除外・保留候補
Gemini：AgentDebug (https://openreview.net/forum?id=PFR4E8583W) は取り下げ・評価者一致度等の理由、Irreversibility Threshold (https://openreview.net/forum?id=vpkPCCferA) は匿名投稿・査読批判等の理由で主要根拠から除外と報告（今回独立確認なし、取り下げだけで内容誤りとはしない）。Adversa AI/Galileo/Dataiku/Pickaxe/Brain Station 23等企業ブログは一次実証の根拠から除外。
ChatGPT追加検索結果のうち、以下は候補として記録し今回の主要根拠には不採用（抜粋のみ、近接5件を優先）：https://link.springer.com/article/10.1007/s44163-026-01373-2 適応的人間介入、https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1997557/full 臨床レビュー（対象領域差）、https://www.sciencedirect.com/science/article/pii/S0001691826019487 意思決定レビュー、https://link.springer.com/article/10.1007/s43681-026-01147-7 監督設計、https://journal.hep.com.cn/eai/EN/10.2738/ENGAI.2026.0012 システム論、https://doi.org/10.1145/3750052 XAIの不完全性、https://www.mdpi.com/2078-2489/17/10/1005 適切な依存レビュー、https://doi.org/10.1002/aaai.12182 検証可能性、https://link.springer.com/article/10.1007/s11023-025-09754-9 信頼と依存の概念、https://arxiv.org/abs/2204.06916 Schemmer先行版候補、https://hci.stanford.edu/publications/2023/xai-cscw-2023.pdf 説明と過依存、https://www.tandfonline.com/doi/pdf/10.1080/12460125.2024.2430731 臨床意思決定（領域違い）。重複版・二次解説・無関係検索結果は主要根拠外。検索APIの返却結果は検索総数でない。
## SRQ1暫定回答（検証中）
既存の監督方式は、人間が計画や実行を確認し修正できる機会を提供するほか、自動制約や監視によって特定リスクを抑える。しかし介入機会があっても品質改善や適切な信頼は保証されない。人間が関与する日常タスクにおける初期・最終計画の品質変化、および操作提案と実行の正誤変化を、判定不能も含めた観測データから成果と対応づけることで、既存の条件平均だけでは見えにくい側面を検討する。先行研究全体で未実施と断定しない。II/IIIは観察された関連の二次分析であって介入効果の因果推定・新規UI効果の実証ではない。
## 次工程
Gemini：A2-L14〜18の原典を優先、特にTU Delft学位論文の著者・日付・データ・指標・分析単位・正誤4分類との重複。A2-L06等取得不能原典の確認箇所・必要最小限の根拠を提示。A2-L05等本文確認と査読版照合、検索結果数・除外理由を整理。ChatGPT：データ由来・版・利用条件監査と研究II/IIIの最終分析、研究Iを統合。今回は新規数値分析・原著データ取得・ライセンス確認・文献PDFのDrive保存は未実施。前回結果を新規実行としない。旧研究は変更しない。本人対応はGeminiへの転送のみ。
