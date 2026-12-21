# V1405 Cas PASJ原稿の更新

ベースは保存版 V1405Cas_main_latest.tex（版28）および V1405Cas_PASJ_chapter4_20261103.zip（版27）。両者の main.tex の一致を確認した。更新版では要旨、§3.2、§5.4、Table 9、議論および結論に平均形状CoGとUV025の結果を反映した。Fig. 6を平均形状CoGに差し替え、旧版でFig. 10に置いていた重複図を削除。Fig. 9は平均形状によるBe II分離、Fig. 13は採択したUV025モデル2条件の組成とBe/Caに更新。§3.2で平均光学的深さプロファイルの作成、118本のフィットと診断線の扱いを記述し、Gaussian CoGを後続の比較節に配置した。本文のBe/Cr分離、UV025モデルの採択条件、誤差評価の記述を図表に合わせた。Saha・深さ・イオン化の旧Gaussian図と旧組成表は比較資料として条件を明記した。

原稿の確認には V1405Cas_PASJ_empirical_text_20261111.pdf を開く。Overleafでは main.tex と同梱の図表・クラスファイルを使い、pdfLaTeXを指定する。こちらで30ページのPDFを生成し、要旨・新図・新表・結論を点検した。参照・引用の未解決はない。既存付録の表組みにはLaTeXの版面警告が残る。

evidence/update_figures.py でFig. 9とFig. 13を再生成できる。evidence/ に数値比較、保存スペクトルからのB0/B1再フィット、Ca H/K背景窓再逆算の入力とコードを収録した。B0/B1比較はCf=0.8、同じ平均形状、赤側成分の位置と幅を固定して実施。Ca比較は記録済みの背景窓EW差を加えたEWと各窓のモデル応答を使用。どちらもB1および採用窓の基準値を再現した。

## 次の計算

cloudy_B0/ はB0のBe II目標を使う構造応答の1条件。UV025のlog nH=10.40の再収束済み中心モデルを初期値とし、8元素の平均残差0.001 dex以内を目標とする。入力の検査済み。Cloudy実計算はkuromiで行う。

```bash
cd cloudy_B0
python3 run.py --dry-run
python3 run.py --execute --jobs 1
```

終了後、returns/V1405Cas_UV025_Be_background_B0_return_part*.zip をすべて返す。
