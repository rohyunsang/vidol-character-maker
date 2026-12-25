# vidol-character-maker

버추얼 아이돌 캐릭터 한 명을 원화부터 언리얼에서 춤추는 상태까지 만드는 [Claude Code](https://claude.com/claude-code) 스킬입니다.

원화 시트 → 기본 몸 → 의상 → 얼굴 → 머리 → 언리얼 설치 → 제작 비디오 순서로 진행합니다. 단계마다 실행 명령, 도면 파일 템플릿, 눈으로 볼 합격 기준이 있습니다.

## 먼저 알아 둘 것

**이 저장소만으로는 캐릭터가 만들어지지 않습니다.** 명령이 부르는 제작 도구(`Tools/r24`, `Tools/r25`)와 바탕 캐릭터는 공개하지 않은 별도 프로젝트 `VIdolShowcase`(Unreal Engine 5.8, Blender 5.2)에 있습니다. 여기에는 순서, 합격 기준, 겪은 문제와 해결, 도면 예제가 들어 있습니다.

## 설치

```bash
git clone https://github.com/rohyunsang/vidol-character-maker ~/.claude/skills/vidol-character-maker
export VIDOL_ROOT=<VIdolShowcase 경로>     # 기본값은 D:/Git/VIdolShowcase
```

Claude Code에서 "새 캐릭터 만들어"라고 하면 스킬이 쓰입니다.

## 구성

| 경로 | 내용 |
|---|---|
| `SKILL.md` | 전체 순서, 단계별 명령과 합격 기준, 지킬 것 |
| `references/` | 단계별 자세한 방법 7개, 겪은 문제와 해결 |
| `scripts/start.py` | 새 캐릭터의 도면 파일을 예제에서 복사 |
| `scripts/status.py` | 끝난 단계, 다시 만들 것, 다음 명령 표시 |
| `templates/` | 오리지널 캐릭터 소이(Soi)를 만든 실제 도면 |

## 확인한 범위

소이 한 명을 만들면서 정리한 절차입니다. 완성된 스킬만으로 다른 캐릭터를 처음부터 만드는 것과 남성형 몸은 아직 시험하지 않았습니다.
