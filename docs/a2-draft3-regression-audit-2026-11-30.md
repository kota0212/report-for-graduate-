# 共同研究報告013｜計画品質回帰モデルの独立再計算とライセンス再確認（2026-11-30 JST）

## 対象・経緯
[報告012](a2-draft3-reproduction-2026-11-30.md)の後続作業。研究A-2、RQ、仮説、章構成を維持。Gemini第2稿査読は未受領。暫定第3稿は報告012で作成済みで、今回Wordを再作成していない。

## 原入力と方法
公開元 RichardHGL/CHI2025_Plan-then-Execute_LLMAgent から userinfo.csv (blob 92ba12588ba0c9acd3a4c99bbf091ca36ede90b2, 24739文字)、user_plan_quality.csv (157cf2c76ac011f92c945a9cc0d8deb30767f476, 39557文字)、userfeedback.csv (106070b00557a62a026467d3d967258c9d91c53c, 11843636文字)、ground_truth.json (da2ea91cfc2a7561d5a62ef7223c69bb78f2726e, 8807文字) を取得。引用符・改行を扱うCSVパーサで結合し、1488行・一意キー1488・欠損なし・ACC_e成功778を確認。取得文字列長はバイト数や独立SHA検証と区別。usertask.csvは本回帰の入力ではなく報告012の記述集計を継承。

[step03_audit.py](../analysis/agent-oversight/step03_audit.py)のモデル、[step01_round02.py](../analysis/agent-oversight/step01_round02.py)の採点規則と[review_draft2_windows.mjs](../analysis/agent-oversight/review_draft2_windows.mjs)のJS採点を参照し、Code ModeのJavaScriptで独立に実装・実行。UPの初期完全/不完全を別々に解析。各層363試行・121人、説明変数は切片、最終完全の指示変数、課題ダミー2個、UE指示変数。二項ロジットのスコア X'(y-p)、情報行列 X'WX を用いてNewton更新（初期係数0、最大100回、最大係数更新絶対値1e-10未満で収束、両モデル8反復）。各試行の課題・実行条件を保ち最終完全を0/1に設定した平均予測確率の差を算出。参加者単位のスコア和によるサンドイッチ共分散に G/(G-1)*(N-1)/(N-k) の有限標本補正（G=121,N=363,k=5）を適用しデルタ法、正規近似±1.96SE。直接標準化は両分類の観測がある課題×実行条件層に限定、層の全試行数で加重。

## 結果
|初期状態|n|参加者|p0|p1|差|SE|95%CI|直接標準化n|直接p0|直接p1|直接差|
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
|完全|363|121|.14205049|.67549900|.53344851|.05421397|.42718913–.63970789|363|.12415236|.67692680|.55277444|
|不完全|363|121|.38770521|.86069475|.47298954|.06576534|.34408947–.60188960|303|.36084140|.52789565|.16705424|

第2稿4-3の53.3pt（42.7–64.0）、47.3pt（34.4–60.2）、直接標準化55.3pt/16.7ptを表示精度まで再現。初期不完全群の非共通支持60試行と疎セルの解釈は変更しない。推定は観測上の関連で因果効果ではない。既存Python/Node CLIを直接実行したわけではなく、コンテナから公開元への接続はDNS解決不能。今回のJS実行ソースは別ファイル化していない。独立した意味的盲検分類、追加の窓単位クラスタ区間推定、全入力の独立バイト照合は未実施。

## ライセンス
TU Delft公式ポータル https://research.tudelft.nl/en/datasets/user-interaction-dataset-for-chi-2025-paper-plan-then-execute-an-/ の配布書誌を確認。Research Software Directory https://research-software-directory.org/software/4tu-chi2025-plan-then-execute-llmagent の CC-BY-4.0 表示を再確認したが、特定配布版の一次ライセンスとは区別。4TU公開版 https://data.4tu.nl/datasets/d34aa48b-9722-4ad4-b108-a62878c1feca/1 は403、4TU v2/articles APIおよびDataCite版別APIは取得不能。原著著者GitHub READMEはコードとデータを用いた科学出版に原著の引用を求めるが、LICENSE、LICENSE.md、anonymized_data/README.md は指定パスで404。一次ライセンスの適用範囲は未確定。個票・限定資料・氏名付きWordを公開しない。本人が配布ページのLicense欄を開ける場合、スクリーンショットまたは権利情報を共有すれば確認を進められる。

## 次工程
A2-04/05/09：主要記述集計（012）に加え回帰と直接標準化を独立再計算済み。第4章の主要数値変更不要。原Python/Node CLI直接実行、全バイト照合、一次ライセンス、Gemini独立査読、引用別添、Mac最終体裁は未完。暫定第3稿を維持し、Gemini査読と今回の確認範囲を統合して最終候補へ。新規実験や研究方針変更は不要。
