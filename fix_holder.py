import pathlib
import re
p = pathlib.Path("/tmp/upstream/app/src/main/java/me/rrmm/guoduo/player/PlayerHolder.kt")
s = p.read_text(encoding="utf-8")
new, n = re.subn(r"(var held by mutableStateOf<HeldFrame\?>\(null\))(; private set)?", r"\1", s, count=1)
if n == 0:
    print("MISS: held decl not found (already ok?)")
else:
    p.write_text(new, encoding="utf-8")
    print("PlayerHolder.kt held -> public OK")
