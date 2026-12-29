cp base84_fo.html index_fo.html && python3 patch_minutes.py && python3 - <<'P'
import re
s=open("/home/claude/fo/index_fo.html").read();open("/home/claude/fo/game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)))
P
node --check game.js && echo SYNTAX
