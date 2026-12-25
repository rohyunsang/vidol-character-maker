---
name: vidol-character-maker
description: 새 버추얼 아이돌 캐릭터 한 명을 원화부터 언리얼에서 춤추는 상태까지 만드는 절차. 원화 시트 → 기본 몸 → 의상 → 얼굴 → 머리 → 언리얼 설치 → 제작 비디오 순서로, 단계마다 실행 명령, 도면 파일 템플릿, 눈으로 볼 합격 기준이 있다. "새 캐릭터 만들어", "캐릭터 하나 제작", "이 원화로 3D 캐릭터", "의상/머리/얼굴만 새로 만들어", "제작 과정 영상" 요청에 쓴다. 이미 있는 캐릭터의 품질만 끌어올릴 때는 character-quality-loop 를 쓴다.
---

# vidol-character-maker

`D:/Git/VIdolShowcase`(UE 5.8, Blender 5.2)에서 오리지널 캐릭터 한 명을 만든다. 도구는 저장소에 있고, 이 스킬에는 순서와 합격 기준과 템플릿이 있다.
실제로 만든 예는 **소이(Soi, R24c91)**다. `templates/`의 파일이 전부 소이를 만든 원본이다.

핵심 생각: **캐릭터 = 도면 파일 다섯 개.** 원화에서 잰 좌표와 색을 파일에 적으면 도구가 메시를 만든다. 생성 AI 메시를 다듬지 않는다.

| 도면 | 내용 | 원화에서 읽는 것 |
|---|---|---|
| `Tools/r25/designs/<name>.sh` | 원화 글 | (원화를 만드는 글) |
| `Tools/r25/designs/<B>_outfit.py` | 옷, 신발 | 기준선 높이, 색, 단추 위치 |
| `Tools/r25/designs/<B>_face.py`, `<B>.args` | 얼굴 | 눈, 눈썹, 속눈썹, 턱 폭 |
| `Tools/r25/HR_<name>.py` | 머리 | 가닥마다 윤곽선 두 개 |
| `Saved/research24/exp/R10-<B>/looks_hair.json` | 머리 재질 | 장식 색, 끝색 |

## 시작

```bash
cd /d/Git/VIdolShowcase && export MSYS2_ARG_CONV_EXCL='*' MSYS_NO_PATHCONV=1 PYTHONIOENCODING=utf-8
S=~/.claude/skills/vidol-character-maker/scripts      # 저장소가 다른 곳에 있으면 export VIDOL_ROOT=<경로>
python -X utf8 $S/start.py R24c92 mina        # 도면 파일을 소이 것에서 복사. 있는 파일은 덮지 않는다
python -X utf8 $S/status.py R24c92 mina       # 끝난 단계, 다시 만들 것, 다음 명령
```

복사한 파일의 값은 아직 전부 소이다. 단계마다 새 원화에서 다시 읽어 바꾼다. 세션이 끊겼으면 `status.py`부터 돌린다.

## 단계

순서를 지킨다. 각 단계는 **합격 기준을 눈으로 본 뒤** 넘어간다. 몸(2)이 끝나면 의상, 얼굴, 머리는 서로 기다리지 않아도 된다.

| # | 단계 | 명령 | 합격 기준 | 자세히 |
|---|---|---|---|---|
| 1 | 원화 6장 | `bash Tools/r24/E_gen.sh run <name> <job>` | 여섯 장이 같은 사람, 눈썹과 두 눈이 다 보임 | [01-concept](references/01-concept.md) |
| 2 | 몸 | `bash Tools/r25/newchar.sh <B> R24c57` | `base.blend`, `b1.blend` 생성 | [02-body](references/02-body.md) |
| 3 | 의상 | `bash Tools/r25/g.sh <out.jpg> "<시점>" <B>` | 원화와 나란히 놓고 기준선 높이가 같음 | [03-outfit](references/03-outfit.md) |
| 4 | 얼굴 | `BS=<B> sh Tools/r25/x1_build.sh f1` | 같은 배율로 겹쳐 눈·입 위치 1mm 안팎, 표정 5개 | [04-face](references/04-face.md) |
| 5 | 머리 | `sh Tools/r25/hr_go.sh HR_<name> <B> <폴더>` | 8방향에서 틈, 파고듦, 배경 비침 없음 | [05-hair](references/05-hair.md) |
| 6 | 언리얼 | `bash Tools/r25/newchar_ue.sh <B> R24c57` | 얼굴 10컷, 춤 8컷, 안무 8컷, 치마 12컷 | [06-unreal](references/06-unreal.md) |
| 7 | 비디오 | `mk_all.sh` → `mk_unreal.py` → `mk_compose.py` | 자막 겹침 없음, 적힌 시간이 실제 기록 | [07-making-of](references/07-making-of.md) |

막히면 [troubleshooting](references/troubleshooting.md)을 먼저 본다. 거기 있는 것은 모두 한 번 이상 실제로 겪은 문제다.

## 반드시 지킬 것

- **오리지널만.** 기존 캐릭터, 아이돌, 실존 인물을 따라 그리지 않는다. 원화 글의 `ORIG` 문장을 지우지 않는다. 성적인 표현은 하지 않고, 기본 몸은 이너슈트를 칠한 상태로만 보여 준다.
- 남이 만든 참고 에셋은 읽기만 한다. 그 파일, 이미지, 수치를 결과물에 넣거나 밖으로 보내지 않는다.
- 이미 있는 캐릭터(유하 R24c57, 하윤 R24c86, 나리 R24c54, 소이 R24c91)의 파일을 새 캐릭터 때문에 고치지 않는다. 공용 도구에 기능을 넣을 때는 새 값이 없으면 예전과 똑같이 움직이게 한다.
- 언리얼 임포트는 **빈 레벨에서만** 한다. 설치 스크립트가 빈 레벨로 바꾼다. `newchar_ue.sh`는 에디터 잠금도 스스로 잡는다.
- 유료 크레딧은 필요 없다. 이 절차는 이미지 생성(캐릭터당 최대 15장)만 쓴다. 크레딧을 쓰는 다른 방법은 사용자에게 먼저 묻는다.
- 커밋은 사용자가 시킬 때만 한다.

## 한 단계를 도는 방법

1. 원화에서 값을 읽는다. 작은 부분은 3배나 6배로 키워 픽셀 좌표를 읽는다.
2. 만든다. 3–5단계는 각각 30초에서 1분이다.
3. **원화와 같은 배율, 같은 시점으로 나란히** 놓고 본다. 전체를 줄인 화면만 보면 틈이나 비침을 놓친다. 의심되는 곳은 잘라서 키운다.
4. 가장 크게 다른 것 하나를 고친다. 세 번 고쳐도 그대로면 값이 아니라 방법을 바꾼다.

엔진에 넣는 것이 가장 느리다(한 번에 약 4분). 블렌더에서 보이는 문제는 블렌더에서 끝낸다. 단, 물리와 춤에서만 보이는 문제가 있으니 6단계 검사는 빠뜨리지 않는다.

## 기록

걸린 시간은 시작할 때부터 `date`로 `Saved/research24/<name>/log/clock.txt`에 적는다. 비디오와 보고에는 이 기록만 쓴다.
끝나면 `Docs/PROCESS.md`에 무엇을 왜 고쳤는지(실패 포함) 적고, `worklog` 스킬로 Notion을 갱신한다.
