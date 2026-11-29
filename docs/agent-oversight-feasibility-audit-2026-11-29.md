# 研究A 成立性監査（2026-11-29 JST、暫定）
関連：[引継ぎ](agent-oversight-pivot-2026-11-29.md)／[判断記録](plan-review.md)／[指導方針](supervisor-research-approach-2026-11-19.md)。従来の教育研究と独立した追補。本人・教員による正式採用は未確認。

## 実施済み：データ所在・利用条件・倫理
- 原著 He et al. (2025), https://arxiv.org/html/2502.01390v1 第4章・第5章・表4/5を照合。248名（63/64/61/60）、各6課題。原著の倫理審査承認・同意取得の記載あり。347名を募集し注意チェック等で除外、計画品質に基づく外れ値除外4名を含む。248名全課題の解析も全募集者のITTとは呼ばない。
- TU Delft公式登録 https://research.tudelft.nl/en/datasets/user-interaction-dataset-for-chi-2025-paper-plan-then-execute-an-/ は2025-02-06公開、DOI 10.4121/D34AA48B-9722-4AD4-B108-A62878C1FECA。DOIおよび版付きDOI・DataCite照会は取得不可。具体的ライセンス未確認。
- 原著GitHub README https://github.com/RichardHGL/CHI2025_Plan-then-Execute_LLMAgent は研究利用時の原著引用を要請する。ルートLICENSEの取得は404。明示的な再利用・再配布条件は未確定。原著の論文ライセンスとデータ・コードのライセンスは別。
- 立命館大学 https://www.ritsumei.ac.jp/research/approach/ethics/mankind/ は学部生の研究を原則委員会申請対象外とするが、指導教員・学部の事前確認を要請。例外あり。二次分析に対する個別判断未取得。公開データでも個票を公開Repoに置かない。原著研究の倫理承認は本研究を自動承認しない。
- GitHub Contents APIのメタデータ確認（生データ未取得・未分析、SHA-256未照合）：
|ファイル|bytes|Git blob SHA|
|---|---:|---|
|userinfo.csv|24739|92ba12588ba0c9acd3a4c99bbf091ca36ede90b2|
|user_plan_quality.csv|39557|157cf2c76ac011f92c945a9cc0d8deb30767f476|
|usertask.csv|606916|acba8421e5f6e33d749a2d54f60a012563d46f35|
|userbehavior.csv|110765|6ed2fd9e2d86b514db5de19a8272de81aab5e006|
|userfeedback.csv|11843666|106070b00557a62a026467d3d967258c9d91c53c|
|ground_truth.json|8807|da2ea91cfc2a7561d5a62ef7223c69bb78f2726e|
|util.py|35799|f62769c257bbc7e47847e9f57c9509674ff88a04|
|calc_measure_action_seq.py|14998|c7176d1e3a5637e66f3df687a35d1e296da56fb5|
|analysis_H3.ipynb|9654|39fe167c155a9f39b44e2fca268f8bdf9e50d20b|
|analysis_H4.ipynb|11852|522c5b3f2de618dc584695ca4cd098c9faca172e|

## 実施済み：公開集計値からの逆算（個票の再現ではない）
原著表4には品質低下除外前の全課題成功率が掲載されている。表5は低下例除外後。以前の報告の全課題群別値は原著表4の課題別ACC_eの丸め値からも再構成できる。各課題の分母を群人数、指標を二値成功率と仮定し、丸め誤差0.005以内の整数候補を列挙、全24セルで一意だった。以下のJavaScriptを実行した（2026-11-29、ChatGPT）。元データを読み込む再現ではない。推測で実行精度の定義を変更しない。

```js
const data=[
["AP-AE",63,[0,.78,.44,.95,.98,.06]],
["AP-UE",64,[0,.72,.42,.89,.91,.23]],
["UP-AE",61,[.10,.66,.36,.75,.92,.03]],
["UP-UE",60,[.13,.75,.52,.82,.90,.22]]
];
const results=data.map(([group,n,p])=>{
 const candidates=p.map(v=>Array.from({length:n+1},(_,i)=>i).filter(i=>Math.abs(i/n-v)<.005+1e-12));
 if(candidates.some(c=>c.length!==1))throw Error("nonunique");
 const counts=candidates.map(c=>c[0]),total=counts.reduce((a,b)=>a+b,0);
 return {group,n,counts,total,denom:n*6,pct:100*total/(n*6)};
});
console.log(results);
```

|条件|逆算成功数（課題1〜6）|合計|全課題%|表5除外後%（公表丸め値）|
|---|---|---|---:|---:|
|AP-AE|0,49,28,60,62,4|203/378|53.7037|54|
|AP-UE|0,46,27,57,58,15|203/384|52.8646|53|
|UP-AE|6,40,22,46,56,2|172/366|46.9945|50|
|UP-UE|8,45,31,49,54,13|200/360|55.5556|58|

結論：全課題群比較自体を新規性とすることはできない。再現・感度確認としては有用。原著の717件中235失敗と過去報告233の差は未解消。公表丸め値から個票・参加者内相関・正確な除外後分母は復元不能。高リスクと初期品質が課題設計上交絡。計画品質・実際の介入で層別した差は因果効果でない。

## 研究空白の初期スクリーニング
- 原著5.2.2, 5.2.3, 5.2.4, 5.3.3は計画悪化・介入効果・失敗原因を既に分析。独自候補は、提案→人間修正→実行→後続工程という時系列で、誤りの起点と残存・継承・修正を区別すること。ログが依存関係や介入前後を識別できるかは未確認。
- Wang et al., 2026-11-09, Dependable Long-Horizon LLM Agents: A Trajectory-Centered Empirical Study of Where Errors Enter and Which Controls Reach Them, https://arxiv.org/abs/2611.13254 （要旨のみ確認、未査読可能性）。誤り起点・伝播・検出・応答・影響の軌跡アノテーションを既に提案。人間監督の行動ログに限定した差分を精査する必要。
- Error-Propagation Modeling for Failure Attribution in LLM-Based Multi-Agent Systems https://arxiv.org/abs/2610.11600 （検索要旨のみ）。伝播モデル自体は新規性としない。
- Fine-Grained Appropriate Reliance https://arxiv.org/html/2501.10909v1 （引継ぎ候補、今回本文未精査）。段階別の人間の依存判断との差分要確認。
- 研究IIIは既存のスキーマ検証、チェックポイント、事前条件/事後条件、依存関係・コスト制約付き検証と比較する必要。単なる最終検証対全工程検証だけでは自明な結果になり得る。予備実験未実施。

## 採否の暫定判断と次工程
現状は継続確定不可。データが実在する点は肯定材料。ライセンス・指導教員確認、元データ再現、過程分析の観測可能性、新規性の4点が残る。11/29中に重大な未解決点が残るなら11/30から当初の教育AI研究に戻るとの本人条件を維持。
1. データ版と利用条件、指導教員の事前確認。生ログは公開Repoに保存しない。
2. 本人提供ファイルまたは原データを非公開環境で取得し、ハッシュ・列・欠損・JSON・全課題結合を検証。原著のH3/H4・失敗分析再実行、2件差の追跡。
3. 少数のログで介入と誤りの前後状態、後続の依存関係、独立した正解が識別可能か試す。判定不能を別集計し、分析手順・評価者一致・参加者単位の区間推定を設計。
4. 既存方式との比較を調べ、同じ検証ルール・予算で検証配置だけを変える被験者不要のパイロットを検討。人間の行動や実社会安全性をシミュレーションで立証したとしない。
本監査は旧研究計画・本文を変更しない。重要な方法・RQの確定は本人未承認。
