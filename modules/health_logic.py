
"""
작성자: 박지연
작성일: 2026.11.22

모듈명: health_logic.py
주요 기능: 핵심 비즈니스 로직 및 CRUD, 통계 연산

클래스:
- HealthManager: 건강정보 관리 및 통계
"""

from health_db import HealthRecord
from health_db import HealthManager as DBHealthManager
import statistics


# ==================================================
# [AI 사용 주석]
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 건강정보 추가, 조회, 검색, 수정 및 삭제 기능을 구현하는 방법을 몰라서 사용
# 사용한 AI 프롬프트: 건강정보를 관리하는 클래스에 CRUD 기능을 구현하는 방법을 알려줘.
# 사용 날짜: 2026.11.22
# ==================================================

class HealthManager(DBHealthManager):

    # 1. 건강정보 추가
    def add_record(self, person):

        if self.get_detail(person.id):
            return False, "이미 존재하는 ID입니다."

        self.records.append(person)
        return True, "건강정보 추가 완료"

    # 2. 전체 목록 조회
    def get_record(self):
        return self.records

    # 3. 건강정보 검색
    def search_record(self, keyword):

        result = []

        for p in self.records:
            if keyword.lower() in p.name.lower() or keyword.lower() in p.id.lower():
                result.append(p)

        return result

    # 4. 상세 조회
    def get_detail(self, patient_id):

        for p in self.records:
            if p.id == patient_id:
                return p

        return None

    # 5. BMI 계산
    def calculate_bmi(self, height, weight):

        if height <= 0 or weight <= 0:
            raise ValueError("키와 몸무게는 0보다 커야 합니다.")

        return round(weight / (height / 100) ** 2, 2)

    # 6. 비만도 판정
    def calculate_status(self, bmi):

        if bmi < 18.5:
            return "저체중"
        elif bmi < 23:
            return "정상"
        elif bmi < 25:
            return "과체중"
        else:
            return "고도비만"

    # 7. 건강정보 수정
    def update_record(self, patient_id, **kwargs):

        person = self.get_detail(patient_id)

        if person is None:
            return False, "해당 ID의 정보가 없습니다."

        allowed = ["name", "birth_year", "gender", "height", "weight"]

        if any(key not in allowed for key in kwargs):
            return False, "수정할 수 없는 항목입니다."

        try:
            height = float(kwargs.get("height", person.height))
            weight = float(kwargs.get("weight", person.weight))
            bmi = self.calculate_bmi(height, weight)
        except (ValueError, TypeError):
            return False, "입력값이 올바르지 않습니다."

        for key, value in kwargs.items():
            setattr(person, key, value)

        person.height = height
        person.weight = weight
        person.bmi = bmi
        person.status = self.calculate_status(bmi)

        self.save_json()
        return True, "건강정보 수정 완료"

    # 8. 건강정보 삭제
    def delete_record(self, patient_id):

        person = self.get_detail(patient_id)

        if person is None:
            return False

        self.records.remove(person)
        self.save_json()

        return True

    # 9. 건강정보 통계
    def get_statistics(self):

        if not self.records:
            return None

        heights = [p.height for p in self.records]
        weights = [p.weight for p in self.records]
        bmis = [p.bmi for p in self.records]

        return {
            "count": len(self.records),
            "height_avg": round(statistics.mean(heights), 2),
            "height_std": round(statistics.pstdev(heights), 2),
            "weight_avg": round(statistics.mean(weights), 2),
            "weight_std": round(statistics.pstdev(weights), 2),
            "bmi_avg": round(statistics.mean(bmis), 2),
            "bmi_std": round(statistics.pstdev(bmis), 2)
        }

# ==================================================
# [AI 사용 주석]
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: HealthManager 클래스의 기능을 이용하여 콘솔에서 메뉴를 선택하고 건강정보를 관리하는 프로그램을 작성하는 방법을 몰라서 사용
# 사용한 AI 프롬프트: 건강정보 추가, 조회, 수정, 삭제, 통계 및 파일 입출력 기능을 메뉴 형식으로 실행할 수 있는 콘솔 프로그램을 작성하는 방법을 알려줘.
# 사용 날짜: 2026.11.22
# ==================================================

def main():

    manager = HealthManager()
    manager.load_json()

    while True:

        print("\n========== 건강정보 관리 시스템 ==========")
        print("1. 추가")
        print("2. 목록 조회")
        print("3. 검색 및 상세조회")
        print("4. 수정")
        print("5. 삭제")
        print("6. 통계 조회")
        print("7. 파일에서 가져오기")
        print("8. 파일로 저장")
        print("0. 종료")

        menu = input("메뉴 선택: ")

        try:

            # 1. 건강정보 추가
            if menu == "1":

                name = input("이름: ")
                birth_year = int(input("출생연도: "))
                gender = input("성별: ")
                height = float(input("키(cm): "))
                weight = float(input("몸무게(kg): "))

                bmi = manager.calculate_bmi(height, weight)
                status = manager.calculate_status(bmi)
                patient_id = manager.generate_patient_id()

                person = HealthRecord(
                    patient_id, name, birth_year, gender,
                    height, weight, bmi, status
                )

                success, message = manager.add_record(person)
                print(message)

                if success:
                    print("환자 ID:", patient_id)

            # 2. 전체 목록 조회
            elif menu == "2":

                records = manager.get_record()

                if not records:
                    print("등록된 정보가 없습니다.")

                for p in records:
                    print(p.to_dict())

            # 3. 검색 및 상세조회
            elif menu == "3":

                keyword = input("이름 또는 ID 입력: ")
                results = manager.search_record(keyword)

                if not results:
                    print("검색 결과가 없습니다.")

                for p in results:
                    print(p.to_dict())

                if results:
                    patient_id = input("상세 조회할 ID: ")
                    person = manager.get_detail(patient_id)

                    if person:
                        print(person.to_dict())
                    else:
                        print("해당 정보가 없습니다.")

            # 4. 건강정보 수정
            elif menu == "4":

                patient_id = input("수정할 환자 ID: ")
                person = manager.get_detail(patient_id)

                if person is None:
                    print("해당 정보가 없습니다.")
                    continue

                print("현재 정보:", person.to_dict())
                print("변경하지 않을 항목은 Enter를 누르세요.")

                kwargs = {}

                name = input("이름: ")
                birth = input("출생연도: ")
                gender = input("성별: ")
                height = input("키(cm): ")
                weight = input("몸무게(kg): ")

                if name:
                    kwargs["name"] = name
                if birth:
                    kwargs["birth_year"] = int(birth)
                if gender:
                    kwargs["gender"] = gender
                if height:
                    kwargs["height"] = float(height)
                if weight:
                    kwargs["weight"] = float(weight)

                if kwargs:
                    success, message = manager.update_record(patient_id, **kwargs)
                    print(message)
                else:
                    print("변경 사항이 없습니다.")

            # 5. 건강정보 삭제
            elif menu == "5":

                patient_id = input("삭제할 환자 ID: ")

                if input("정말 삭제하시겠습니까? (y/n): ").lower() == "y":
                    if manager.delete_record(patient_id):
                        print("삭제 완료")
                    else:
                        print("해당 정보가 없습니다.")

            # 6. 통계 조회
            elif menu == "6":

                result = manager.get_statistics()

                if result is None:
                    print("통계 데이터가 없습니다.")

                else:
                    print("전체 인원:", result["count"])
                    print("평균 키:", result["height_avg"])
                    print("키 표준편차:", result["height_std"])
                    print("평균 몸무게:", result["weight_avg"])
                    print("몸무게 표준편차:", result["weight_std"])
                    print("평균 BMI:", result["bmi_avg"])
                    print("BMI 표준편차:", result["bmi_std"])

            # 7. 파일에서 가져오기
            elif menu == "7":

                file_type = input("파일 형식 (json/csv/txt/pickle): ").lower()

                if file_type == "json":
                    manager.load_json()
                elif file_type == "csv":
                    manager.load_csv()
                elif file_type == "txt":
                    manager.load_txt()
                elif file_type == "pickle":
                    manager.load_pickle()
                else:
                    print("지원하지 않는 파일 형식입니다.")

            # 8. 파일로 저장
            elif menu == "8":

                file_type = input("파일 형식 (json/csv/txt/pickle): ").lower()

                if file_type == "json":
                    manager.save_json()
                elif file_type == "csv":
                    manager.save_csv()
                elif file_type == "txt":
                    manager.save_txt()
                elif file_type == "pickle":
                    manager.save_pickle()
                else:
                    print("지원하지 않는 파일 형식입니다.")

            # 0. 종료
            elif menu == "0":

                print("프로그램을 종료합니다.")
                break

            else:
                print("잘못된 메뉴입니다.")

        except ValueError as e:
            print("입력 오류:", e)


if __name__ == "__main__":
    main()
