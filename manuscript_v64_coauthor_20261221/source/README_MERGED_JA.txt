V1405 Cas PASJ原稿 118線・三段組成図の誤差棒更新版（2026-11-12）

Overleafには main.tex、pasj02.cls、references.bib、ルートの補助tex、
fig/、tables/ を同じ階層で反映する。main.tex を pdfLaTeX でコンパイルする。
確認用PDFは V1405Cas_PASJ_Fig9_doublet_20261112.pdf。

Fig. 4(g)に弱線48本から作った光学的深さテンプレートを追加。
作図コードは evidence/build_opacity_template_figure.py。
Fig. 6は弱線48本の平均光学的深さプロファイルを使う118線CoG。
Fig. 9はBe IIとCr IIの分離。Fig. 13は柱密度比、LTE/Saha、非LTE組成の三段図。
Fig. 13には評価済みの16–84百分位をキャップ付きの誤差棒で示す。
Sahaの誤差棒は電離分率固定。下段は8元素のCloudy局所応答による条件付き観測区間、Feは規格化点。
Fig. 14は512組の柱密度比の誤差伝播と元素Be/Caへの伝播。
Fig. 13と14にはUV025の基準密度 log nH=10.40 を使用。
密度10.45とのBe/Ca差は本文の密度感度として記載。
Table 8は基準モデルのBe/Caと娘核7Li換算。
Fig. 10–11とTable 9は118線・採択26モデルのガウス解析との比較。
Fig. 12は実測プロファイル版UV025 B1の深さ分布。作図コードと集計は evidence/UV025_B1_depth/。
旧深さ比較図は evidence/depth_profiles_gaussian_comparison.pdf に収録。
付録には118線・採択26モデルの三段組成比較図を収録。
evidence/empirical_composition/ にFig. 13・14の再現コードと入力を同梱。
新しいCloudy計算は実行していない。cloudy_B0/ は次の計算用入力。

CoGの方法節とFig. 4・6の説明を更新。弱線選定、背景再規格化、参照曲線と個別残差の定義を明記。

Fig. 13の誤差棒はB1の条件付き観測誤差。Fig. 14(b)と本文にB0のCloudy再収束結果（B1比−0.047 dex）を追加。
B0の再収束値と判定結果は evidence/empirical_composition/inputs/ に収録。

17条件のCloudy応答と512組の伝播をFig. 13に反映。Fig. 14(a)にもMg Iを追加。応答行列・検証・作図データは evidence/empirical_composition/ に収録。

Fig. 12は1段幅、Fig. 13は旧Fig. 16と同じ掲載幅。V IIの表示と非LTE組成を採用しない理由を明記。

Fig. 9(b)は二重線の各遷移を青・赤、主LVCと副成分を実線・破線で表示。
