Overleaf用の修正版プロジェクト（2026-12-21-P34fix）

【確実な使い方】
このZIPをOverleafで新規プロジェクトとしてアップロードしてください。
Main documentは V1405Cas_layoutfix.tex、CompilerはpdfLaTeXです。

既存プロジェクトへ反映する場合：
V1405Cas_layoutfix.tex、fig/velocity.pdf、fig/cog_empirical_CaHK_MgI.pdf、
fig/diagnostic_overlay.pdf、tables/diagnostic_lines.texをアップロード・上書きし、
Settings > Main documentを V1405Cas_layoutfix.tex に変更してください。
新しいTeXだけでも改ページ修正は反映されます。残り4ファイルは波長表記の修正です。

【確認した相違】
受領したmain.texには密度差の説明は反映済みでしたが、謝辞・Data Availabilityを
短縮する直前の3箇所が未反映でした。図3ファイルと診断線表にも4046/5184表記が
残っていました。pasj02.clsは一致しています。

旧名main.texとの取り違えを避けるため、主ファイル名を変更しました。
旧コンパイルPDFはソースZIPから除外しました。科学的数値は変更していません。
