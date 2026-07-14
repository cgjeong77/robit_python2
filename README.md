 ROBIT Python Internship - Day 2

2026년 7월 14일 ROBIT Python 인턴 과제-2입니다.

## 실행 환경

- Python 3.13
- Visual Studio Code
- Windows 11

## 과제-1: 학생 성적 파일 처리

`students.csv` 파일에서 학생의 이름과 점수를 읽어 유효한 데이터만 `clean_students.csv`에 저장하는 프로그램입니다.

유효한 학생의 인원수, 평균 점수, 최고 점수는 `summary.json` 파일에 저장합니다.

`csv.reader`, `csv.writer`를 이용한 기본 구현과 `csv.DictReader`, `csv.DictWriter`를 이용한 추가 구현을 하나의 파일에 포함했습니다.

잘못된 점수나 형식은 `ValueError`로 처리하고, 입력 파일이 없는 경우에는 `FileNotFoundError`를 처리합니다.

### 사용 라이브러리

- `csv`
- `json`

## 과제-2: 로봇 배터리 상태 시각화

여러 로봇의 배터리 잔량을 분석하고 막대그래프로 시각화하는 프로그램입니다.

배터리 잔량에 따라 상태를 `Enough`, `Warning`, `Charge Needed`로 구분하며, 전체 로봇의 평균 배터리도 함께 표시합니다.

생성된 그래프는 `robot_battery_chart.png` 파일로 저장됩니다.

### 외부 라이브러리

- Matplotlib

## 사용 기술

- Python 3.13
- CSV 및 JSON 파일 입출력
- 예외 처리
- 리스트와 딕셔너리
- 함수와 조건문
- Matplotlib 데이터 시각화
