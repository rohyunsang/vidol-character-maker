# 1. 원화

도면 `Tools/r25/designs/<name>.sh`에 `WHO AGE HAIR ACC EYES OUTFIT BACK LEFT BALD` 아홉 줄을 영어로 쓴다. `E_gen.sh`가 여기에 자세, 배경, 선 스타일 문장을 붙인다.

```bash
bash Tools/r24/E_gen.sh prompt <name> 01_front          # 돈 안 드는 확인
bash Tools/r24/E_gen.sh run <name> 01_front             # 한 장, 45–77초 (소이 기준)
bash Tools/r24/E_gen.sh verdict <name> 01_front 1 OK "이유"
bash Tools/r24/E_gen.sh accept <name> 01_front 1        # 다음 그림들이 이 파일을 첨부로 쓴다
```

순서: `01_front` → `06_hair` → `02_back` → `04_face` → `03_left` → `06c_hair3`. 한 번에 하나씩만 돌린다(결과를 "가장 새 그림"으로 찾기 때문). 캐릭터당 15장이 상한이다.

## 글 쓰는 법
- 머리는 **큰 가닥 몇 개**인지 숫자로 쓴다. "five or six large smooth tapered clumps". 잔머리, 얇은 끈, 레이스, 사슬은 쓰지 않는다.
- 앞머리는 눈썹 위에서 끝나게 쓴다. 눈과 눈썹이 가려지면 얼굴을 잴 수 없다.
- 옷 색은 배경(#D8D8D8)과 확실히 다르게 하고, 필요하면 색 번호를 적는다.
- 한쪽에만 있는 장식은 "her left"로 쓰고 `LEFT`에도 적는다.
- 나이는 성인으로 쓴다.

## 합격 기준
- 정면이 정말 정면이다(어깨 높이와 발 위치가 좌우 대칭). A 포즈이고 팔이 몸에서 떨어져 있다.
- 머리 끝부터 신발 바닥까지 다 들어 있다.
- 뒤, 옆, 얼굴 시트의 옷 줄 수, 단추 수, 장식 위치가 정면과 같다. 다르면 정면을 믿고, 크게 다르면 다시 그린다.
- `06_hair`와 `06c_hair3`의 앞모습이 같은 가닥 구성이다. 이 두 장이 머리 도면이다.
