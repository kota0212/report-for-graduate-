# 実行ログの版差確認手順（2026-11-29）

本人提供ファイルに対してのみ実行。原本を上書きしない。公開元のblobとバイト同一性を確認してから分析する。CRLF位置は公開元blobの取得テキストから確認したLF分割0始まりの添字。

```python
from pathlib import Path
import hashlib
import sys
src, dst = map(Path, sys.argv[1:3])
b = src.read_bytes()
assert hashlib.sha256(b).hexdigest() == "cdd83a38715af144bcbe629a472dfd042af21a60b4e24d2545d87e10400107f4"
lines = b.split(b"\n")
for i in [679, 680, 1183, 5612, 5613, 6688, 15979]:
    lines[i] += b"\r"
out = b"\n".join(lines) + b"\n"
assert len(out) == 11843666
assert hashlib.sha1(b"blob " + str(len(out)).encode() + b"\0" + out).hexdigest() == "106070b00557a62a026467d3d967258c9d91c53c"
assert hashlib.sha256(out).hexdigest() == "c3cab98b9396799702ef6a6bcba003f89ab570524ac07f293cad3b8a428535d4"
dst.write_bytes(out)
```
修正済みファイルはローカル非公開保管。原著の配布元・版・利用条件は別途確認。個票を研究Repoにアップロードしない。
