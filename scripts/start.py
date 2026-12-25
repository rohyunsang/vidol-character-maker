"""python -X utf8 start.py <build, e.g. R24c92> <name, lower case, e.g. mina> [--dry <folder>]
Copies the worked example (Soi) as the design files of a new character, with her id and name replaced. Never overwrites a file.
Everything copied is still SOI'S DESIGN: every value has to be redrawn from the new concept (see references/)."""
import os, re, sys
B, N = sys.argv[1:3]; R = os.environ.get("VIDOL_ROOT", "D:/Git/VIdolShowcase").rstrip("/"); T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "templates"); dry = sys.argv[sys.argv.index("--dry") + 1] if "--dry" in sys.argv else None
if not re.fullmatch(r"R24c\d+", B) or not re.fullmatch(r"[a-z]+", N): sys.exit("build must look like R24c92, name must be lower-case letters")
D = "Tools/r25/designs/"; F = {"concept.sh": D + N + ".sh", "outfit.py": D + B + "_outfit.py", "face.py": D + B + "_face.py", "face.args": D + B + ".args", "hair.py": "Tools/r25/HR_%s.py" % N, "video.json": D + N + "_video.json", "looks_hair.json": "Saved/research24/exp/R10-%s/looks_hair.json" % B}
if not dry and os.path.isdir("%s/Content/VIdol/Characters/%s" % (R, B)): sys.exit(B + " is already in Unreal, take another number")
for a, b in F.items():
    if a == "looks_hair.json" and not dry and not os.path.isdir(os.path.dirname(R + "/" + b)): print("later (after newchar.sh):", b); continue
    p = os.path.join(dry or R, b)
    if os.path.exists(p) and a != "looks_hair.json": print("kept, exists already:", b); continue
    s = open(os.path.join(T, a), encoding="utf-8").read(); s = s.replace("R24c91", B).replace("soi", N).replace("Soi", N.capitalize()).replace("소이", N.capitalize()).replace("D:/Git/VIdolShowcase", R)
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8", newline="\n").write(s); print("written:", b)
