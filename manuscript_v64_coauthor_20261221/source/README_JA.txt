V1405 Cas PASJ 第4章追記版（2026-11-03）

ZIP直下のmain.tex、primary_lines.tex、references.bib、abundance_uncertainties.tex、pasj02.cls、
fig/をOverleafへアップロードしてください。main.texをメイン文書、pdfLaTeXをコンパイラに指定。
manuscript.pdfは確認用。chapter4.texは章の抜粋なのでmain.texから追加inputしないでください。

第4章を4節に展開し、計算条件の表、Saha/Cloudy図のキャプション、参考文献3件を追加。
観測値、採用組成、既存14図のデータは変更していません。
根拠データと数値確認はchapter4_evidence/。

2026-11-03 UV025定義追記：第4.2節・Table6を更新。計算結果・採択モデルは変更していません。
chapter4_evidence/UV025_definition に原資料、照合コード、検証結果、確認図を収録。
chapter4.texは抜粋でありmain.texからinputされません。本文更新はmain.texを使用してください。

第4.2節に固定半径・Fe/H・停止柱密度の位置付けと、BB_062を基準として維持する理由を追記。reference_assumptions_audit.pyで数値照合。計算・図の変更なし。

第4.3節とTable7に凍結ターゲットに対する準位残差を追記。残差の定義と誤差棒に含まれないモデル不一致を説明。再現コードと準位別CSVを追加。計算結果・図の変更なし。

第4章通読修正：構成・温度の使い分けを明確化、UV025詳細を付録4へ移動、第6章にCrの解釈上の制約を追加。計算値の変更なし。

2026-11-03 Cr II出典更新：Tableの注記・第3章・付録3・参考文献を改訂。29本のL17原表一致とRU5本の未完了事項を区別。Ward2023感度試験を追記。採用gf・EW・CoG基準解・組成図は変更なし。CrII_source_verification/とCrII_atomic_sensitivity/に根拠・コードを収録。

2026-11-03 Ti II監査更新：旧記録の「Ti II 6本は原表未照合」は解決済み。W13採用全28本がWood2013電子Table4と一致。最新データはTiII_RU_source_verification/。RUは全採用セットでFe II5本・Cr II5本の原配布数値照合が未完了。採用数値・解析結果は不変。

2026-11-04 RU監査更新：著者SRON配布ファイルを取得し10本を対応確認。旧記録の「著者配布データ取得不能」は解消。旧VALD版との同一性は未確定。gf置換・除外CoG試験を付録へ追記。現採用109本と解析基準解は維持。最新根拠はRU_author_source_verification/、RU_CoG_sensitivity/。
