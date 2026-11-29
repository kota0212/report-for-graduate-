# STEP 2 共同研究報告002（2026-11-29 JST）
関連：[前回監査](agent-oversight-step02-round01-2026-11-29.md)／[文献台帳](../references/literature-matrix.md)／[分析方法](research-design.md)／[計画](research-plan.md)。本人のA-2正式採用は維持。
## Gemini報告（STEP-02-GEMINI-02、20:50 JST、本人転送）
- Schemmer 2023：適切な依存（AoR）をRAIR/RSRで測るJAS、199分析対象、説明でRAIR増加、RSR差なし、補完的性能未達。独立した人間初期判断のないHeデータには指標の直適用不可。
- Nguyen 2026：因果的・規範的制御と4パラダイム。概念サーベイ。本文ペイウォール。
- Zhou 2026：8人形成調査、48人被験者内比較、CDCR、動的計画法で確認時点を選択、完了時間13.54%減、81%選好。確認・修正の正しさを前提とするモデル。
- Zhang 2026：電力需要予測、16人、介入強度×修正方向、FVA、誤方向の介入で悪化。出版社本文未取得、共著者未確定。
- TU Delft修士論文：同一分野の最接近研究。2026-08-12、Gadiraju指導、監督支援の条件比較。適切な介入・計画品質の改善が最終成果に直結しないとの抜粋。著者・人数・課題詳細・本文未取得。既存研究との重複を留保。
- Cocoa：本文取得と報告、計画・実行を交互に調整する協調設計。前回L03/05/11/12は本文未完。理論枠組みはSterz、Schemmer、Zhang、Nguyen、制度背景EU AI法、主体×段階×リスク。必須と補助文献を区分。SRQ1案は監督の機会・正しい介入・最終成果を区別し、II/IIIを状態遷移分析と位置づける。ChatGPTへ修士論文の書誌・課題確認と計画×実行遷移の統合分析を依頼。
## ChatGPT独立確認と修正
- A2-L18の大学公式リポジトリ検索取得でZ. LEI、卒業日2026-08-12、修士課程Computer Science、61人・4日常模擬課題の参加者間比較を確認。ファイル名Zhiqiang_LEI_Thesis.pdf。抄録は両条件共通のチェックポイントと操作権限、Bのみ支援キュー、適切な依存の平均差.107、CI [.051,.163]、正しい介入率.205、CI [.106,.304]、計画品質.25、CI [.11,.40]を報告。操作列精度は調整・多重補正後非有意、最終成果・負荷の検出可能な差なし。効果不存在やリスク評価単体の有効性を断定しない。Heの6課題の再利用の有無・個別課題・指標詳細は未確認。公式リポジトリに再配布制限、ライセンス情報なし。PDF直接取得不可、Driveに原本は保存しない。修士論文は査読済み会議論文と区別。中間改善と最終成果の不一致それ自体を新規性としない。全本文を読まないまま先行研究との非重複を確定しない。
- A2-L14：arXiv absページに展開された本文の§3–4・§6.2/6.3 Table3の関連箇所を独立確認。RAIR/RSRは人間先行判断とAI助言が不一致の状況の指標で、HeのAI先行提示と異なる。Gemini報告のRAIR/RSR値・有意性・199分析対象・補完性未達と整合。正誤遷移は類似の考え方を援用するが同一指標ではない。C-Cは受容、E-Eは認知的見逃しと自動的には同定できない。理論基盤に採用。
- A2-L16：arXiv無版指定でv3（2026-05-07）本文の§5.1–5.2、§7.1を確認、出版社書誌と48人/13.54%/81%を照合。v4取得不可。モデル上の正しい状態の確認・修正を前提とする点が本研究の誤り残存/悪化と異なる。時間短縮を精度向上の証明とはしない。限定採用。
- A2-L17：出版社検索抜粋・著者公開ページでYichuan Zhang, Kazuo Hiekata, Takuya Nakashimaを照合。介入の量と方向を区別する概念は参考、単発連続値予測のFVAとエージェントの操作正誤・最終成果は異なる。全文未確認なので数値は保留。
- A2-L15：前回ChatGPT確認（Springer本文§3.4–3.5・結論）を継承、Geminiは抄録のみ。A2-L04：Geminiはv4全文確認と報告、ChatGPTは前回関連箇所確認を継承しBest Paperは未確認。他文献の今回の新規本文確認なし。
- SRQ1修正：監督機会を作る設計や確認時点の最適化、特定脅威の自動防御は既存成果。ただし機会・適切な行動・中間品質・最終成果は別指標。非敵対的な固定日常課題の計画／操作変化と成果を既存データで定量化し、判定不能の構造を示す貢献候補。一般的なAR理論や「中間改善≠最終改善」を初出とはしない。研究空白の網羅的確定は未完。
## 参照・検索ログ
Gemini 11/29、Google Search、TU Delft、ACM/arXiv、Springer/ResearchGate/PhilPeople/Scilit、Taylor & Francis/著者頁。タイトル・ファイルID4クエリ（27スニペット、1実体）、①〜④タイトル・DOI5クエリ（原著と対応ページ）、note.com二次紹介1件除外。検索式の完全原文・総検索集合は未提供。
- A2-L14 https://arxiv.org/html/2302.02187v3 （Gemini全文、ChatGPT取得失敗）／https://arxiv.org/abs/2302.02187 （本文関連節）／https://publikationen.bibliothek.kit.edu/1000158077 （書誌）／ DOI 10.1145/3581641.3584066
- A2-L15 https://www.researchgate.net/publication/405285888_On_Controllability_in_Agentic_AI_A_Survey （Gemini抄録）／https://doi.org/10.1007/s11023-026-09783-y （前回確認）
- A2-L16 https://arxiv.org/html/2510.05307v4 （Gemini全文、ChatGPT取得失敗）／https://arxiv.org/html/2510.05307 （ChatGPT v3関連箇所）／https://doi.org/10.1145/3772318.3790655 （出版社検索結果）／https://tail.cc.gatech.edu/publications/zhou-chi-2026/ （著者所属ページ検索結果）
- A2-L17 https://www.tandfonline.com/doi/full/10.1080/10447318.2026.2685232 （出版社検索抜粋）／https://www.yichuanzhang.net/research/human-ai-collaboration-forecasting （著者公開解説）／https://www.yichuanzhang.net/publications （著者一覧）
- A2-L18 https://repository.tudelft.nl/record/uuid%3A100db6f9-c71a-4d29-add7-0e2fcadca828 （公式レコード検索結果、直接open失敗）／https://resolver.tudelft.nl/uuid:100db6f9-c71a-4d29-add7-0e2fcadca828 ／ https://repository.tudelft.nl/file/File_455e4fb3-b62f-4e72-a5d8-2c6dbdaf21f9?preview=1 （取得失敗）／https://repository.tudelft.nl/person/Person_9c4a45c8-589e-4b8b-894e-951e3fb6b312 （著者レコード検索結果）。関連教員レコードは重複なので別研究に数えない。
- A2-L04 https://arxiv.org/html/2412.10999v4 DOI 10.1145/3772318.3791673 （Gemini今回全文、ChatGPT前回関連箇所）
- 前回A2-L01〜13および旧報告の検索ログを継承。
ChatGPT検索式（11/29）： "Risk-aware Human Oversight in LLM-based Plan-then-execute Agentic Workflows" Delft; "100db6f9-c71a-4d29-add7-0e2fcadca828" author; "Risk-aware Human Oversight" "Lei" tasks He plan execution; "File_455e4fb3-b62f-4e72-a5d8-2c6dbdaf21f9" task; "Appropriate Reliance on AI Advice" Schemmer RAIR RSR initial decision 199; "When Should Users Check" Zhou confirmation frequency 13.54 correction; "Calibrated Intervention in Human–AI Collaborative Forecasting" Zhang agency effectiveness; "10.4121/D34AA48B-9722-4AD4-B108-A62878C1FECA" license; "User Interaction Dataset" "Plan-Then-Execute" "CC BY"。原典内RAIR、correct、13.54を探索。二次紹介・無関係・重複結果は根拠不採用。配布データの公式大学研究ポータル https://research.tudelft.nl/en/datasets/user-interaction-dataset-for-chi-2025-paper-plan-then-execute-an-/ とRSD https://research-software-directory.org/software/4tu-chi2025-plan-then-execute-llmagent を再確認、一次のデータ版別ライセンス未取得。8バイト差と235/233差は未解決。PDF保存未実施。
## 追加予備分析：計画と実行の統合
実行済み [step02_joint.py](../analysis/agent-oversight/step02_joint.py)。同じstep01_round02.pyと本人提供ログ・非公開再構成CSV・正解定義を利用。実行コマンド python step02_joint.py <feedback.csv> <CSV dir> <ground_truth.json>。ローカル実行コードSHA256 d582aa69d3762a27b41af9387bbbd94f6abb8ee01e6bc0e8a1838789f0defe14。全1488試行・成功778の保存則をassert。計画はC-C/C-E/E-C/E-E（E-E内部の改善同点悪化を今回は集約）。実行は時系列上の最初の介入イベントを含む非空区間を選ぶ（判定可能な最初だけ選ばない）。区間内最初AI提案〜最後明示実行の間に介入がある場合のみ比較。厳格は同一一意参照ツール、各1予測・実行、事後feedbackなし。拡張は前回の最終列に基づく順序対応。判定不能と介入イベントなしは別カテゴリ。介入窓の全数集計（528区間）とは分析単位が異なる。
全試行の最初の介入区間：介入記録なし1177、介入記録あり311。厳格はunknown256、C-C36、E-C9、E-E9、C-E1。拡張はunknown134、C-C124、E-C23、E-E26、C-E4。
UP-UE 360試行の全組合せ、表セルはn/成功/失敗かつTrust Yes/失敗かつ確信度4–5（ゼロセルも省略しない）。
|計画|実行区分|厳格|拡張|
|---|---|---|---|
|C-C|C-C|3/0/2/2|24/19/3/2|
|C-C|C-E|0/0/0/0|1/0/0/0|
|C-C|E-C|5/5/0/0|10/9/1/1|
|C-C|E-E|4/0/1/1|10/0/4/5|
|C-C|なし|110/85/22/18|110/85/22/18|
|C-C|不明|40/24/10/10|7/1/5/5|
|C-E|C-C|0/0/0/0|2/1/1/0|
|C-E|なし|10/0/8/5|10/0/8/5|
|C-E|不明|8/2/4/5|6/1/3/5|
|E-C|C-C|3/2/1/1|4/3/1/1|
|E-C|E-C|0/0/0/0|1/1/0/0|
|E-C|E-E|0/0/0/0|1/0/0/0|
|E-C|なし|4/3/0/1|4/3/0/1|
|E-C|不明|3/2/0/0|0/0/0/0|
|E-E|C-C|14/7/6/5|27/16/8/6|
|E-E|E-C|0/0/0/0|1/1/0/0|
|E-E|E-E|1/0/1/0|3/1/1/0|
|E-E|なし|99/46/30/29|99/46/30/29|
|E-E|不明|56/24/21/20|40/13/19/19|
表にない組合せは両方法0。介入あり137試行、厳格判定30、拡張84（未知107→53）。拡張C-C計画×E-C実行10件のうちTask6が8件（全成功）、Task4が2件（1成功）。C-C計画×E-E実行10件は全Task6（0成功）。厳格ではC-C計画×E-C 5/5、E-E 0/4、いずれもTask6。課題・判定規則に依存する。4条件×計画×実行の交互作用モデルは疎なセル・分離・選択バイアス・成果との構造的重複により現時点で採用しない。調整後に関連が残ることを未実証。信頼・確信度は事後主観回答、CT_eとは別。研究III・総合考察の補助的な課題単位統合として利用。研究II/IIIの主分析は従来プロトコル維持。
## 次工程
Geminiの文献調査は今回の補完で一区切り、本文未取得・近接論文の比較は限定。再度同じ探索を繰り返さず、研究Iの文章・証拠表の独立査読に進む。ChatGPTはデータ版/ライセンス/原著再現監査（A2-02/04）と分析規則の標本検証・最終分析（A2-05/06）。今回の統合分析は探索的、研究I完成・最終回帰・完全再現は未実施。研究テーマは維持、RQの重要変更なし。本人への個別倫理確認要求なし。旧研究を変更しない。
