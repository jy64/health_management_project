
# ==========================================
# [AI 활용 내역]
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 건강정보 관리 및 파일 저장/불러오기 코드 작성과 설명
# 사용한 AI 프롬프트: 건강관리 프로그램의 health_db.py 코드를 작성하고
# 각 코드의 역할을 파이썬 초보자도 이해할 수 있도록 설명해줘.
# 사용한 사람: [박지연]
# 사용 날짜: 2026-11-16
# ==========================================

# 필요한 도구들을 가져오는 부분
import csv       # CSV 파일을 저장하고 불러올 때 사용하는 도구
import json      # JSON 파일을 저장하고 불러올 때 사용하는 도구
import pickle    # 파이썬 객체를 그대로 저장하고 불러올 때 사용하는 도구
from datetime import datetime  # 현재 날짜와 시간을 알려주는 도구


# 1. 건강정보를 담는 클래스
class HealthRecord:
    # 한 사람의 건강정보를 담는 상자라고 생각하면 됨

    def __init__(self, id, name, birth_year, gender, height, weight, bmi, status):
        # 새로운 건강정보를 만들 때 필요한 정보들
        self.id = id                  # 환자 번호
        self.name = name              # 이름
        self.birth_year = birth_year  # 태어난 연도
        self.gender = gender          # 성별
        self.height = height          # 키
        self.weight = weight          # 몸무게
        self.bmi = bmi                # BMI 수치
        self.status = status          # BMI에 따른 건강 상태

    # 건강정보를 딕셔너리 형태로 바꾸는 기능
    def to_dict(self):
        # 딕셔너리는 이름표가 붙어 있는 데이터 묶음이라고 생각하면 됨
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
    

# 2. 건강정보를 관리하는 클래스
class HealthManager:
    # 여러 사람의 건강정보를 모아서 관리하는 역할

    def __init__(self):
        # 처음에는 저장된 건강정보가 없으므로 빈 목록을 만듦
        self.records = []

    # 환자 번호를 자동으로 만드는 기능
    def generate_patient_id(self):
        # 현재 연도를 가져옴 (예: 2026)
        year = datetime.now().year

        # 첫 번째 환자 번호는 1부터 시작
        count = 1

        # 이미 등록된 사람들을 한 명씩 확인
        for p in self.records:

            # 기존 환자 번호가 올해 만들어진 번호인지 확인
            if p.id.startswith("P" + str(year)):
                count += 1

        # P2026-0001과 같은 형식으로 번호를 만듦
        # zfill(4)는 숫자를 네 자리로 만들어 주는 기능
        return "P" + str(year) + "-" + str(count).zfill(4)


    # 3. JSON 파일 저장 및 불러오기
    # ======================================
    # JSON 파일로 건강정보 저장
    def save_json(self):

        # 저장할 데이터를 담을 빈 목록
        data = []

        # 등록된 사람들을 한 명씩 확인
        for p in self.records:

            # 사람의 정보를 딕셔너리로 바꿔 목록에 추가
            data.append(p.to_dict())

        # data 폴더 안의 health_data.json 파일을 쓰기 모드로 열기
        with open("data/health_data.json", "w", encoding="utf-8") as f:

            # 데이터를 JSON 형식으로 파일에 저장
            # ensure_ascii=False는 한글이 깨지지 않게 해줌
            # indent=4는 보기 좋게 들여쓰기를 해줌
            json.dump(data, f, ensure_ascii=False, indent=4)

        # 저장이 끝났다는 메시지 출력
        print("JSON 저장 완료")


    # JSON 파일에서 건강정보 불러오기
    def load_json(self):

        try:
            # 저장된 JSON 파일을 읽기 모드로 열기
            with open("data/health_data.json", "r", encoding="utf-8") as f:

                # 파일 안에 있는 데이터를 읽어옴
                data = json.load(f)

            # 기존 목록을 비움
            self.records = []

            # 파일에서 가져온 사람들의 정보를 한 명씩 확인
            for person_dict in data:

                # 딕셔너리 정보를 HealthRecord 객체로 바꿈
                person = HealthRecord(**person_dict)

                # 만들어진 사람 정보를 목록에 추가
                self.records.append(person)

            print("JSON 불러오기 완료")

        # 파일이 없으면 오류 대신 안내 메시지 출력
        except FileNotFoundError:
            print("JSON 파일이 없습니다.")


    # 4. CSV 파일 저장 및 불러오기
    # ======================================
    # CSV 파일로 건강정보 저장
    def save_csv(self):

        # CSV 파일을 쓰기 모드로 열기
        with open("data/health_data.csv", "w",
                  newline="", encoding="utf-8-sig") as f:

            # CSV 파일에 내용을 작성할 도구 만들기
            writer = csv.writer(f)

            # 첫 번째 줄에 각 정보의 이름을 작성
            writer.writerow([
                "id", "name", "birth_year", "gender",
                "height", "weight", "bmi", "status"
            ])

            # 등록된 사람들을 한 명씩 확인
            for p in self.records:

                # 한 사람의 정보를 CSV 파일에 한 줄로 저장
                writer.writerow([
                    p.id, p.name, p.birth_year, p.gender,
                    p.height, p.weight, p.bmi, p.status
                ])

        print("CSV 저장 완료")


    # CSV 파일에서 건강정보 불러오기
    def load_csv(self):

        try:
            # 기존 건강정보 목록을 비움
            self.records = []

            # CSV 파일을 읽기 모드로 열기
            with open("data/health_data.csv", "r",
                      encoding="utf-8-sig") as f:

                # 첫 번째 줄의 이름을 기준으로 데이터를 읽음
                reader = csv.DictReader(f)

                # 파일에 있는 사람들의 정보를 한 명씩 확인
                for person_dict in reader:

                    # 읽어온 정보를 HealthRecord 객체로 만듦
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

                    # 만든 사람 정보를 목록에 추가
                    self.records.append(person)

            print("CSV 불러오기 완료")

        except FileNotFoundError:
            print("CSV 파일이 없습니다.")


    # 5. TXT 파일 저장 및 불러오기
    # ======================================
    # TXT 파일로 건강정보 저장
    def save_txt(self):

        # TXT 파일을 쓰기 모드로 열기
        with open("data/health_data.txt", "w", encoding="utf-8") as f:

            # 등록된 사람들을 한 명씩 확인
            for p in self.records:

                # 한 사람의 정보를 쉼표로 구분해서 저장
                # \n은 다음 줄로 넘어가라는 뜻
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
            # 기존 건강정보 목록을 비움
            self.records = []

            # TXT 파일을 읽기 모드로 열기
            with open("data/health_data.txt", "r", encoding="utf-8") as f:

                # 파일을 한 줄씩 읽음
                for line in f:

                    # 줄바꿈을 없애고 쉼표를 기준으로 나눔
                    row = line.strip().split(",")

                    # 나눈 정보를 HealthRecord 객체로 만듦
                    person = HealthRecord(
                        row[0],          # 환자 번호
                        row[1],          # 이름
                        int(row[2]),     # 태어난 연도
                        row[3],          # 성별
                        float(row[4]),   # 키
                        float(row[5]),   # 몸무게
                        float(row[6]),   # BMI
                        row[7]           # 건강 상태
                    )

                    # 만든 사람 정보를 목록에 추가
                    self.records.append(person)

            print("TXT 불러오기 완료")

        except FileNotFoundError:
            print("TXT 파일이 없습니다.")


    # 6. Pickle 파일 저장 및 불러오기
    # ======================================
    # Pickle 파일로 건강정보 저장
    def save_pickle(self):

        # Pickle 파일을 쓰기 모드로 열기
        # wb는 바이너리(컴퓨터가 읽는 데이터) 쓰기 모드
        with open("data/health_data.pkl", "wb") as f:

            # records 목록 전체를 Pickle 형식으로 저장
            pickle.dump(self.records, f)

        print("Pickle 저장 완료")


    # Pickle 파일에서 건강정보 불러오기
    def load_pickle(self):

        try:
            # Pickle 파일을 읽기 모드로 열기
            # rb는 바이너리 읽기 모드
            with open("data/health_data.pkl", "rb") as f:

                # 파일에 저장된 건강정보를 그대로 가져옴
                self.records = pickle.load(f)

            print("Pickle 불러오기 완료")

        except FileNotFoundError:
            print("Pickle 파일이 없습니다.")
