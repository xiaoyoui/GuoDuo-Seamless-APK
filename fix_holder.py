import pathlib
p = pathlib.Path("/tmp/upstream/app/src/main/java/me/rrmm/guoduo/player/PlayerHolder.kt")
s = p.read_text(encoding="utf-8")
old = "var held by mutableStateOf<HeldFrame?>(null); private set"
new = "var held by mutableStateOf<HeldFrame?>(null)"
assert old in s, "held decl not found"
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("PlayerHolder.kt held -> public OK")