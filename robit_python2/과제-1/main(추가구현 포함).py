import csv   # CSV 파일 처리
import json  # JSON 파일 처리


INPUT_FILE = "students.csv"
OUTPUT_CSV = "clean_students.csv"
OUTPUT_JSON = "summary.json"

USE_DICT_VERSION = False  # False: reader/writer, True: DictReader/DictWriter


def save_summary(students):
    scores = [student["score"] for student in students]

    if scores:
        summary = {
            "count": len(scores),                            # 유효한 학생 수
            "average": round(sum(scores) / len(scores), 2), # 평균
            "max_score": max(scores)                        # 최고점
        }
    else:
        summary = {
            "count": 0,
            "average": 0,
            "max_score": None
        }

    with open(OUTPUT_JSON, "w", encoding="utf-8") as file:
        json.dump(summary, file, ensure_ascii=False, indent=4)  # 통계를 JSON으로 저장


def process_with_reader_writer():
    valid_students = []

    try:
        with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file)  # reader를 사용해 CSV 읽기
            next(reader, None)         # 첫 번째 행인 header 건너뛰기

            for line_number, row in enumerate(reader, start=2):
                try:
                    if len(row) != 2:
                        raise ValueError("열의 개수가 올바르지 않습니다.")

                    name = row[0].strip()
                    score = int(row[1].strip())  # score를 int로 변환

                    if score < 0 or score > 100:  # 0~100 범위 검사
                        raise ValueError("점수가 0~100 범위를 벗어났습니다.")

                    valid_students.append({
                        "name": name,
                        "score": score
                    })

                except ValueError as error:
                    print(f"{line_number}행 오류: {error}")  # 이유 출력 후 다음 행 처리

        with open(OUTPUT_CSV, "w", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file)  # writer를 사용해 CSV 저장
            writer.writerow(["name", "score"])

            for student in valid_students:
                writer.writerow([student["name"], student["score"]])  # 유효한 행만 저장

        save_summary(valid_students)  # 인원수, 평균, 최고점을 JSON으로 저장
        print("성적 정리가 완료되었습니다.")

    except FileNotFoundError:
        print(f"{INPUT_FILE} 파일을 찾을 수 없습니다.")  # 파일이 없을 때 예외 처리


def process_with_dict_reader_writer():
    valid_students = []

    try:
        with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)  # 추가 구현: DictReader 사용

            for row in reader:
                try:
                    if row.get("name") is None or row.get("score") is None:
                        raise ValueError("열의 형식이 올바르지 않습니다.")

                    name = row["name"].strip()
                    score = int(row["score"].strip())

                    if score < 0 or score > 100:
                        raise ValueError("점수가 0~100 범위를 벗어났습니다.")

                    valid_students.append({
                        "name": name,
                        "score": score
                    })

                except ValueError as error:
                    print(f"{reader.line_num}행 오류: {error}")

        with open(OUTPUT_CSV, "w", encoding="utf-8-sig", newline="") as file:
            writer = csv.DictWriter(  # 추가 구현: DictWriter 사용
                file,
                fieldnames=["name", "score"]
            )
            writer.writeheader()
            writer.writerows(valid_students)

        save_summary(valid_students)
        print("DictReader/DictWriter 방식 처리가 완료되었습니다.")

    except FileNotFoundError:
        print(f"{INPUT_FILE} 파일을 찾을 수 없습니다.")


def main():
    if USE_DICT_VERSION:
        process_with_dict_reader_writer()
    else:
        process_with_reader_writer()


if __name__ == "__main__":
    main()