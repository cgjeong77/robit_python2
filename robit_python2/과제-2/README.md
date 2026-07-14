# 로봇 배터리 상태 시각화 프로그램

## 프로젝트 소개

이 프로젝트는 2026년 7월 14일 ROBIT Python 과제-2입니다.

파이썬 외부 라이브러리인 `Matplotlib`을 활용하여 여러 로봇의 배터리 잔량을 막대그래프로 시각화합니다.

각 로봇의 이름과 배터리 잔량은 리스트 안의 딕셔너리 형태로 저장하였습니다. 조건문을 이용하여 배터리 잔량에 따른 상태를 구분하고, 전체 로봇의 평균 배터리 잔량도 계산합니다.

## 주요 기능

- 여러 로봇의 이름과 배터리 잔량 관리
- 배터리 잔량에 따른 상태 분류
- 로봇별 배터리 상태 터미널 출력
- 전체 로봇의 평균 배터리 계산
- 로봇별 배터리 잔량 막대그래프 생성
- 배터리 상태에 따른 막대 색상 변경
- 그래프를 PNG 이미지 파일로 저장

## 배터리 상태 기준

- 60% 이상: `Enough`
- 20% 이상 60% 미만: `Warning`
- 20% 미만: `Charge Needed`

그래프에서는 상태를 쉽게 구분할 수 있도록 막대 색상을 다르게 설정하였습니다.

- Enough: 초록색
- Warning: 주황색
- Charge Needed: 빨간색

## 프로젝트 파일 구성

```text
과제-2
├─ main.py
├─ requirements.txt
├─ README.md
└─ robot_battery_chart.png
```

- `main.py`: 로봇 배터리 상태를 분석하고 그래프를 생성하는 실행 파일
- `requirements.txt`: 프로그램 실행에 필요한 외부 라이브러리 목록
- `README.md`: 프로젝트 설명과 실행 방법
- `robot_battery_chart.png`: 프로그램 실행 후 생성되는 그래프 이미지

## 사용한 데이터 구조

로봇 정보는 리스트 안에 여러 개의 딕셔너리를 넣는 방식으로 저장하였습니다.

```python
robots = [
    {"name": "Robot-A", "battery": 85},
    {"name": "Robot-B", "battery": 52},
    {"name": "Robot-C", "battery": 17},
    {"name": "Robot-D", "battery": 73},
    {"name": "Robot-E", "battery": 34}
]
```

각 딕셔너리에는 로봇의 이름을 나타내는 `name`과 배터리 잔량을 나타내는 `battery`가 저장되어 있습니다.

## 사용한 함수

### get_battery_status()

배터리 잔량을 전달받아 `Enough`, `Warning`, `Charge Needed` 중 하나의 상태를 반환합니다.

### get_bar_color()

배터리 잔량에 따라 그래프에 사용할 막대 색상을 반환합니다.

### print_robot_status()

각 로봇의 이름, 배터리 잔량, 배터리 상태를 터미널에 출력합니다.

### calculate_average_battery()

모든 로봇의 배터리 잔량을 더한 후 로봇의 수로 나누어 평균 배터리를 계산합니다.

### create_battery_chart()

Matplotlib을 이용하여 로봇별 배터리 막대그래프를 생성합니다. 생성된 그래프는 `robot_battery_chart.png` 파일로 저장됩니다.

### main()

로봇 데이터를 만들고 프로그램의 각 기능을 순서대로 실행합니다.

## 외부 라이브러리 설치

이 프로젝트에서는 데이터 시각화를 위해 외부 라이브러리인 `Matplotlib`을 사용하였습니다.

Matplotlib은 다음 명령어를 사용하여 설치하였습니다.

```bash
python -m pip install matplotlib
```

## 설치된 라이브러리 버전 확인 및 명시

설치된 Matplotlib의 버전은 다음 명령어를 사용하여 확인하였습니다.

```bash
python -m pip show matplotlib
```

확인된 버전은 다음과 같습니다.

```text
Matplotlib 3.11.0
```

## requirements.txt 작성

설치된 외부 라이브러리와 버전 정보를 `requirements.txt` 파일에 저장하기 위해 다음 명령어를 사용하였습니다.

```bash
python -m pip freeze > requirements.txt
```


## 프로그램 실행 방법

다음 명령어를 입력합니다.

```bash
python main.py
```

## 실행 결과

프로그램을 실행하면 터미널에 다음과 비슷한 결과가 출력됩니다.

```text
=== Robot Battery Status ===
Robot-A: 85% - Enough
Robot-B: 52% - Warning
Robot-C: 17% - Charge Needed
Robot-D: 73% - Enough
Robot-E: 34% - Warning

Average battery: 52.2%

Chart saved: robot_battery_chart.png
```

프로그램 실행 후 로봇별 배터리 잔량을 나타내는 그래프 창이 표시되며, 과제-2 폴더에 다음 이미지 파일이 생성됩니다.

```text
robot_battery_chart.png
```

## 사용 기술

- Python
- Matplotlib 3.11.0
- 리스트
- 딕셔너리
- 조건문
- 반복문
- 함수
- 리스트 컴프리헨션
- 파일 경로 처리

## 작성일

2026년 7월 14일