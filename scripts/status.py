"""python -X utf8 status.py <build> <name> : which steps of the character are finished, what is out of date, and the next command."""
import os, sys, glob
B, N = sys.argv[1:3]; R = os.environ.get("VIDOL_ROOT", "D:/Git/VIdolShowcase").rstrip("/") + "/"; X = R + "Saved/research24/exp/R10-%s/" % B; C = R + "Saved/research24/exp/E1-I06-concept-%s-01/" % N; D = R + "Tools/r25/designs/"; U = R + "Content/VIdol/Characters/%s/" % B
m = lambda p: os.path.getmtime(p) if os.path.exists(p) else 0
S = [("0 도면 파일", [D + N + ".sh", D + B + "_outfit.py", D + B + "_face.py", R + "Tools/r25/HR_%s.py" % N], [], "python -X utf8 <skill>/scripts/start.py %s %s" % (B, N)),
     ("1 원화", [C + j + ".png" for j in ("01_front", "02_back", "03_left", "04_face", "06_hair", "06c_hair3")], [], "bash Tools/r24/E_gen.sh run %s <job> ; ... accept %s <job> <N>" % (N, N)),
     ("2 몸", [X + "base.blend", X + "b1.blend"], [], "bash Tools/r25/newchar.sh %s R24c57" % B),
     ("3 의상", [X + "g.blend"], [D + B + "_outfit.py", X + "b1.blend"], 'bash Tools/r25/g.sh Saved/research24/%s/o1.jpg "--views front,left,back --res 1000 --z 0.82 --s 1.68 --asp 0.62" %s' % (N, B)),
     ("4 얼굴", [X + "face.blend", X + "x1_face.json"], [D + B + "_face.py", D + B + ".args"], "BS=%s sh Tools/r25/x1_build.sh f1   (다음 face.blend, tex/*.png, x1_face.json 을 한 칸 위로 복사)" % B),
     ("5 머리", [X + "hair_ok.blend"], [R + "Tools/r25/HR_%s.py" % N], "sh Tools/r25/hr_go.sh HR_%s %s Saved/research24/%s/h1   (보고 괜찮으면 hair.blend 를 hair_ok.blend 로 복사)" % (N, B, N)),
     ("6 언리얼", [U + "Mesh/SK_%s_%s.uasset" % (B, p) for p in ("Body", "Outfit", "Shoes", "Hair")] + [U + "Anim/ABP_%s_PP_Tuned.uasset" % B], [X + f for f in ("g.blend", "face.blend", "hair_ok.blend")], "bash Tools/r25/newchar_ue.sh %s R24c57" % B),
     ("7 비디오", [R + "Docs/video/%s_making.mp4" % N], [U + "Mesh/SK_%s_Body.uasset" % B], "references/07-making-of.md")]
nxt = None
for nm, out, src, cmd in S:
    miss = [os.path.basename(p) for p in out if not m(p)]; old = [os.path.basename(p) for p in src if out and not miss and m(p) > min(m(q) for q in out) + 1]
    print("%-10s %s" % (nm, "없음: " + ", ".join(miss) if miss else "다시 만들어야 함: " + ", ".join(old) + " 가 더 새것" if old else "됨")); nxt = nxt or ((miss or old) and cmd)
print("다음:", nxt or "남은 단계 없음. 엔진 검사(references/06-unreal.md)까지 했는지 확인")
