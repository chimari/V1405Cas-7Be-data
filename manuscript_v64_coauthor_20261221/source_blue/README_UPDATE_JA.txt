今回の差し替え

・main.tex、fig/be_empirical_B1.pdf、fig/cog_empirical_CaHK_MgI.pdf、
  tables/diagnostic_lines.tex を同じ相対パスでOverleafへ上書き。
・三段組成図のファイル名を empirical_abundance_pattern.pdf に変更。
  fig/ にこのファイルも追加。図番号はLaTeXの参照で管理。
・診断線表のCSVも更新。⁷Be II 3130/3131のB1のEWは85.0/45.7 mÅ。
  旧フィットの条件付き誤差は流用せず、表では未算出を示す。
・118線の主CoGと他の診断点は保存済みの値を使用。
・組成図と誤差伝播図のBe点およびCloudyのBe組成値は旧入力の参考結果。
  今回の原稿ではその範囲を明記。Cloudyは実行していない。
・今回の再現コードは evidence/be_lvc/fit_be_lvc.py、
  evidence/empirical_cog/build.py の順。過去のCloudy用入力は履歴として同梱。
