
"""
작성자: 박지연
작성일: 2026.11.16

모듈명: health_db.py
주요 기능: 건강정보 데이터 관리 및 파일 입출력
사용 파일 형식: JSON, CSV, TXT, Pickle

클래스:
- HealthRecord: 개인 건강정보 저장
- HealthManager: 건강정보 목록 및 파일 관리
"""


import csv
import json
import pickle
from datetime import datetime


# ==================================================
# [AI 사용 주석]
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 건강정보를 저장하고 관리하는 클래스 작성 방법을 몰라서 사용
# 사용한 AI 프롬프트: 건강 기록에 필요한 정보를 저장하고 관리할 수 있도록 클래스의 구조를 구성하는 방법을 알려줘.
# 사용 날짜: 2026.11.16
# ==================================================

class HealthRecord:

    # 건강정보를 저장할 때 필요한 항목 설정
    def __init__(self, id, name, birth_year, gender, height, weight, bmi, status):
        self.id = id
        self.name = name
        self.birth_year = birth_year
        self.gender = gender
        self.height = height
        self.weight = weight
        self.bmi = bmi
        self.status = status

    # 건강정보를 딕셔너리 형태로 변환
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "birth_year": self.birth_year,
            "gender": self.gender,
            "height": self.height,
            "weight": self.weight,
            "bmi": self.bmi,
            "status": self.status
        }


# ==================================================
# [AI 사용 주석]
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 환자 식별번호를 자동으로 생성하는 방법을 몰라서 사용
# 사용한 AI 프롬프트: 환자마다 중복되지 않는 ID를 부여하고, 연도와 일련번호를 활용하는 방법을 설명해줘.
# 사용 날짜: 2026.11.16
# ==================================================

class HealthManager:

    def __init__(self):
        self.records = []

    # 건강정보 목록에 새로운 환자 추가
    def add_record(self, person):
        self.records.append(person)
        print("건강정보 추가 완료")

    # 건강정보 목록 출력
    def print_records(self):

        print("\n===== 건강정보 목록 =====")

        for p in self.records:
            print(p.to_dict())

    # 원래 데이터와 불러온 데이터 비교
    def check_records(self, original_records):

        original_data = []

        for p in original_records:
            if isinstance(p, dict):
                original_data.append(p)
            else:
                original_data.append(p.to_dict())

        loaded_data = []

        for p in self.records:
            loaded_data.append(p.to_dict())

        if original_data == loaded_data:
            print("데이터가 일치합니다.")
            return True
        else:
            print("데이터가 일치하지 않습니다.")
            return False

    # 현재 연도와 환자 수를 이용해 고유 ID 생성
    def generate_patient_id(self):
        year = datetime.now().year
        count = 1

        for p in self.records:
            if p.id.startswith("P" + str(year)):
                count += 1

        return "P" + str(year) + "-" + str(count).zfill(4)


    # JSON 파일로 건강정보 저장
    def save_json(self):

        data = []

        for p in self.records:
            data.append(p.to_dict())

        with open("data/health_data.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

        print("JSON 저장 완료")

    # JSON 파일에서 건강정보 불러오기
    def load_json(self):

        try:
            with open("data/health_data.json", "r", encoding="utf-8") as f:
                data = json.load(f)

            self.records = []

            for person_dict in data:
                person = HealthRecord(**person_dict)
                self.records.append(person)

            print("JSON 불러오기 완료")

        except FileNotFoundError:
            print("JSON 파일이 없습니다.")


    # ==================================================
    # [AI 사용 주석]
    # AI 종류: ChatGPT (GPT-6)
    # AI 사용 목적: CSV 파일로 건강정보를 저장하고 불러오는 방법을 몰라서 사용
    # 사용한 AI 프롬프트: 건강 기록을 CSV 파일로 저장하고, 파일을 읽어 객체로 변환하는 방법을 알려줘.
    # 사용 날짜: 2026.11.16
    # ==================================================

    # CSV 파일로 건강정보 저장
    def save_csv(self):

        with open("data/health_data.csv", "w",
                  newline="", encoding="utf-8-sig") as f:

            writer = csv.writer(f)

            writer.writerow([
                "id", "name", "birth_year", "gender",
                "height", "weight", "bmi", "status"
            ])

            for p in self.records:
                writer.writerow([
                    p.id, p.name, p.birth_year, p.gender,
                    p.height, p.weight, p.bmi, p.status
                ])

        print("CSV 저장 완료")

    # CSV 파일에서 건강정보 불러오기
    def load_csv(self):

        try:
            self.records = []

            with open("data/health_data.csv", "r",
                      encoding="utf-8-sig") as f:

                reader = csv.DictReader(f)

                for person_dict in reader:

                    person = HealthRecord(
                        person_dict["id"],
                        person_dict["name"],
                        int(person_dict["birth_year"]),
                        person_dict["gender"],
                        float(person_dict["height"]),
                        float(person_dict["weight"]),
                        float(person_dict["bmi"]),
                        person_dict["status"]
                    )

                    self.records.append(person)

            print("CSV 불러오기 완료")

        except FileNotFoundError:
            print("CSV 파일이 없습니다.")


    # ==================================================
    # [AI 사용 주석]
    # AI 종류: ChatGPT (GPT-6)
    # AI 사용 목적: TXT 파일에 데이터를 저장하고 다시 불러오는 방법을 몰라서 사용
    # 사용한 AI 프롬프트: 건강 기록을 텍스트 파일에 한 줄씩 저장하고 다시 불러오는 방법을 설명해줘.
    # 사용 날짜: 2026.11.16
    # ==================================================

    # TXT 파일로 건강정보 저장
    def save_txt(self):

        with open("data/health_data.txt", "w", encoding="utf-8") as f:

            for p in self.records:
                f.write(
                    p.id + "," + p.name + "," +
                    str(p.birth_year) + "," + p.gender + "," +
                    str(p.height) + "," + str(p.weight) + "," +
                    str(p.bmi) + "," + p.status + "\n"
                )

        print("TXT 저장 완료")

    # TXT 파일에서 건강정보 불러오기
    def load_txt(self):

        try:
            self.records = []

            with open("data/health_data.txt", "r", encoding="utf-8") as f:

                for line in f:
                    row = line.strip().split(",")

                    person = HealthRecord(
                        row[0],
                        row[1],
                        int(row[2]),
                        row[3],
                        float(row[4]),
                        float(row[5]),
                        float(row[6]),
                        row[7]
                    )

                    self.records.append(person)

            print("TXT 불러오기 완료")

        except FileNotFoundError:
            print("TXT 파일이 없습니다.")


    # ==================================================
    # [AI 사용 주석]
    # AI 종류: ChatGPT (GPT-6)
    # AI 사용 목적: Pickle을 이용하여 객체 리스트를 저장하고 불러오는 방법을 몰라서 사용
    # 사용한 AI 프롬프트: 파이썬 객체 목록을 Pickle 파일로 저장하고 원래 객체 형태로 복원하는 방법을 알려줘.
    # 사용 날짜: 2026.11.16
    # ==================================================

    # Pickle 파일로 건강정보 저장
    def save_pickle(self):

        with open("data/health_data.pkl", "wb") as f:
            pickle.dump(self.records, f)

        print("Pickle 저장 완료")

    # Pickle 파일에서 건강정보 불러오기
    def load_pickle(self):

        try:
            with open("data/health_data.pkl", "rb") as f:
                self.records = pickle.load(f)

            print("Pickle 불러오기 완료")

        except FileNotFoundError:
            print("Pickle 파일이 없습니다.")


#if __name__ == "__main__":
#    test()