import sys
src, dst = sys.argv[1], sys.argv[2]
out = []
for ch in open(src, encoding="utf-8", errors="replace").read():
    o = ord(ch)
    if ch == '.':
        out.append('c')
    elif 33 <= o <= 97:
        out.append(chr(o + 29))
    else:
        out.append(ch)
open(dst, "w", encoding="utf-8").write("".join(out))
