# 7. 제작 비디오

1920×1080, 30fps, 소이 기준 100초. 모든 화면이 실제 파일에서 나온다: 원화 그림, 완성 모델의 부품이 만든 순서대로 나타나는 블렌더 장면, 엔진 녹화.

```bash
M=D:/Git/VIdolShowcase/Saved/research24/<name>/mk
bash Tools/r25/making/mk_all.sh <B> $M Tools/r25/HR_<name>.py                                      # 블렌더 1440장, 약 80초
sh Tools/r25/hr_lock.sh python Tools/r25/making/mk_unreal.py Tools/r25/designs/<name>_video.json    # 엔진 660장, 약 11분. 뒤에서 돌린다
python -X utf8 Tools/r25/making/mk_compose.py Tools/r25/designs/<name>_video.json --test 45,500,900,1100,1700,2000,2300,2900   # 표본 확인
python -X utf8 Tools/r25/making/mk_compose.py Tools/r25/designs/<name>_video.json                   # 전체, Docs/video/<name>_making.mp4
```

`<name>_video.json`에 바꿀 것: `name`, `accent`, `sheets`와 `steps`의 자막(옷 종류가 다르면 전부), `inset`의 원화 자르기 상자, `times`.

- `times`는 `clock.txt`에 적힌 시각만 쓴다.
- 의상 장면은 `mk_blender.py`가 조각을 높이와 크기로 구분한다(`socks`, `skirt`, `jacket`...). 옷 구성이 다르면 그 줄의 조건을 고친다. 머리 장면의 왼쪽 선은 `HR_<name>.py`의 `A1 = [...]`, `F("fA", A1, A2` 형태를 읽으므로 이 모양을 지킨다.
- 음악은 스크립트가 직접 합성한다. 저작권 있는 곡을 넣지 않는다.
- `m.blend`는 엔진에 마지막으로 설치한 것이어야 한다. 고친 뒤에는 `mk_all.sh`부터 다시 한다.
