# 6. 언리얼

```bash
sh Tools/editor.sh                                      # 꺼져 있을 때만. 뜨는 동안 C++ 을 빌드하지 않는다
bash Tools/r25/newchar_ue.sh <B> R24c57 > Saved/research24/<name>/log/ue1.log 2>&1      # 약 4–6분
tail -3 Saved/research24/<name>/log/ue1.log             # "installed HH:MM:SS" 가 나와야 끝이다
```

한 번에 하는 일: 잠금 → (처음만) 춤 파일 복사 → 합치기 → 몸·의상·신발·머리를 따로 내보내기 → 빈 레벨 → 임포트 → 재질 → 얼굴 그림 → 춤 → 머리 물리 → 무대 레벨. 다시 돌려도 된다. 고친 뒤에도 같은 명령을 쓴다.

**`installed` 전에 캡처하지 않는다.** 중간에 "pie"라고 나와도 그 뒤에 다시 레벨이 바뀐다. 그때 찍으면 검은 화면이나 옛 모델이 나온다.

캐릭터 선택 메뉴에 넣으려면 `Source/VIdol/VICustomizePanel.cpp`의 `Characters[]`에 한 줄 더하고, 에디터를 닫은 뒤 `sh Tools/build.sh`. Live Coding만 하면 재시작 때 사라진다.

## 검사
```bash
sh Tools/r25/hr_lock.sh sh -c "python Tools/r25/hr_shots.py D:/.../face.png <B> --set face --eye 149; \
  python Tools/r25/hr_shots.py D:/.../dance.png <B> --set dance --eye 149; python Tools/r25/hr_shots.py D:/.../choreo.png <B> --set choreo --eye 149; \
  python Tools/r25/skirt_shots.py D:/.../skirt.jpg <B>"
```
네 장에 약 1분 30초. 화면을 줄여 한 번 보고, 이상한 곳은 잘라 키워 다시 본다. 소이의 치마 틈과 앞머리 틈은 줄인 화면에서 "고쳐졌다"고 잘못 보았다. **치마 밑단과 앞머리 옆은 항상 키워서 본다.**

- **face**: 원화와 같은 인상, 목과 몸의 피부색이 이어짐, 반측면 비침 없음.
- **dance, choreo**: 머리가 흔들리고 몸을 뚫지 않음. 손이 머리를 지나지 않음.
- **skirt**: 12컷 모두 허벅지나 이너슈트가 앞으로 나오지 않음. 뚫리면 밑단 앞뒤 반지름을 10–20mm 넓힌다(물리 값보다 먼저).
- 기존 캐릭터도 한 컷씩 찍어 달라진 것이 없는지 본다. 공용 도구나 C++을 고쳤을 때는 꼭 한다.
