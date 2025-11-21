from pathlib import Path
from datetime import datetime

today = datetime.now()
ty_str = today.strftime("%Y/%m/%d %H:%M")

inf = Path("C:\\Users\\kjyos\\Downloads\\東京五日市カントリー倶楽部.html")
outf = Path("C:\\Users\\kjyos\\OneDrive\\ドキュメント\\reserve.html")

#文字列置換
s = inf.read_text(encoding='shift-JIS')
up_s1 = s.replace("<h1>予約確認</h1>","<h2>予約確認"+ty_str+"</h2>")
up_s2 = up_s1.replace("</span><span>","，")

#出力ファイルを作成して1行ずつ書き込む
with outf.open(mode='w', encoding='shift-JIS') as f:  # 'w' は書き込みモード
    for line in s.splitlines():
        if line.strip():  # 空行を除外
            f.write(line + '\n')  # 各行を書き込み
