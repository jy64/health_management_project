
"""
작성자: 박지연
작성일: 2026.12.01
모듈명: health_gui.py
주요 기능: 건강정보 관리 GUI

AI 사용 주석
- AI 종류: ChatGPT (GPT-6)
- AI 사용 목적: GUI 요구사항 확인 후 수정 요청
- 사용한 프롬프트: 내가 만든 GUI 설계도 보고 구현/요구서를 참고하여 기존 GUI 코드의 누락된 기능을 수정해줘.
- 사용한 사람: 박지연
- 사용 날짜: 2026.12.01
"""

from tkinter import *
from tkinter import ttk, messagebox
from .health_db import HealthRecord
from .health_logic import HealthManager
import statistics


class HealthGUI:

    def __init__(self, window):
        self.window = window
        self.window.title("건강정보 관리 시스템")
        self.window.geometry("650x500")

        self.manager = HealthManager()
        self.manager.load_json()
        self.selected_id = None

        self.create_widgets()
        self.show_records()

    # 화면 구성
    def create_widgets(self):

        Label(
            self.window,
            text="건강정보 관리 시스템",
            font=("맑은 고딕", 16, "bold")
        ).pack(pady=8)

        # 입력 영역
        top = Frame(self.window)
        top.pack(fill="x", padx=10, pady=5)

        input_frame = LabelFrame(top, text="입력할 내용")
        input_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

        self.entries = {}
        fields = ["이름", "출생연도", "성별", "키(cm)", "몸무게(kg)"]

        for i, field in enumerate(fields):
            Label(input_frame, text=field).grid(
                row=i // 3, column=(i % 3) * 2, padx=4, pady=5
            )

            entry = Entry(input_frame, width=10)
            entry.grid(
                row=i // 3, column=(i % 3) * 2 + 1, padx=3, pady=5
            )
            self.entries[field] = entry

        button_frame = LabelFrame(top, text="입력 버튼")
        button_frame.pack(side="right", fill="y")

        Button(
            button_frame, text="검색", width=9,
            command=self.search_record
        ).pack(padx=8, pady=12)

        # 출력 영역
        output_frame = LabelFrame(self.window, text="출력")
        output_frame.pack(fill="both", expand=True, padx=10, pady=5)

        self.table = ttk.Treeview(
            output_frame, show="headings", height=5
        )
        self.table.pack(fill="both", expand=True, padx=5, pady=5)
        self.table.bind("<<TreeviewSelect>>", self.select_record)

        # 기능 버튼
        bottom = Frame(self.window)
        bottom.pack(fill="x", padx=10, pady=8)

        Button(
            bottom, text="상세조회", width=13, height=4,
            command=self.detail_record
        ).pack(side="left", expand=True, fill="both", padx=3)

        Button(
            bottom, text="목록조회", width=13, height=4,
            command=self.show_records
        ).pack(side="left", expand=True, fill="both", padx=3)

        manage_frame = Frame(bottom)
        manage_frame.pack(side="left", padx=3)

        Button(
            manage_frame, text="추가", width=9,
            command=self.add_record
        ).pack(fill="x", pady=2)

        Button(
            manage_frame, text="수정", width=9,
            command=self.update_record
        ).pack(fill="x", pady=2)

        Button(
            manage_frame, text="삭제", width=9,
            command=self.delete_record
        ).pack(fill="x", pady=2)

        Button(
            manage_frame, text="통계", width=9,
            command=self.show_statistics
        ).pack(fill="x", pady=2)

    # 입력값 확인
    def get_input(self):
        name = self.entries["이름"].get().strip()
        birth = self.entries["출생연도"].get().strip()
        gender = self.entries["성별"].get().strip()
        height = self.entries["키(cm)"].get().strip()
        weight = self.entries["몸무게(kg)"].get().strip()

        if not all([name, birth, gender, height, weight]):
            raise ValueError("모든 입력칸을 작성해 주세요.")

        birth = int(birth)
        height = float(height)
        weight = float(weight)

        if birth <= 0:
            raise ValueError("올바른 출생연도를 입력해 주세요.")

        if height <= 0 or weight <= 0:
            raise ValueError("키와 몸무게는 0보다 커야 합니다.")

        return name, birth, gender, height, weight

    # 표에 목록 표시
    def display_records(self, records):
        columns = (
            "id", "name", "birth", "gender",
            "height", "weight", "bmi", "status"
        )
        headings = [
            "ID", "이름", "출생연도", "성별",
            "키", "몸무게", "BMI", "비만도"
        ]

        self.selected_id = None
        self.table.delete(*self.table.get_children())
        self.table["columns"] = columns

        for column, heading in zip(columns, headings):
            self.table.heading(column, text=heading)
            self.table.column(column, width=75, anchor="center")

        for person in records:
            self.table.insert(
                "", END, iid=person.id,
                values=(
                    person.id, person.name, person.birth_year,
                    person.gender, person.height, person.weight,
                    person.bmi, person.status
                )
            )

    # 건강정보 추가
    def add_record(self):
        try:
            name, birth, gender, height, weight = self.get_input()

            bmi = self.manager.calculate_bmi(height, weight)
            status = self.manager.calculate_status(bmi)
            patient_id = self.manager.generate_patient_id()

            person = HealthRecord(
                patient_id, name, birth, gender,
                height, weight, bmi, status
            )

            success, message = self.manager.add_record(person)

            if success:
                self.manager.save_json()
                self.show_records()
                self.clear_input()
                messagebox.showinfo(
                    "등록", message + "\nID: " + patient_id
                )
            else:
                messagebox.showwarning("등록", message)

        except ValueError as error:
            messagebox.showerror("입력 오류", str(error))

    # 목록 조회
    def show_records(self):
        self.display_records(self.manager.get_record())

    # 검색
    def search_record(self):
        keyword = self.entries["이름"].get().strip()

        if not keyword:
            messagebox.showwarning(
                "검색", "이름이나 ID를 입력해 주세요."
            )
            return

        results = self.manager.search_record(keyword)
        self.display_records(results)

        if not results:
            messagebox.showinfo("검색", "검색 결과가 없습니다.")

    # 표에서 선택한 사람의 정보를 입력칸에 표시
    def select_record(self, event=None):
        selected = self.table.selection()

        if not selected:
            return

        person = self.manager.get_detail(selected[0])

        if person is None:
            return

        self.selected_id = person.id

        values = [
            person.name,
            person.birth_year,
            person.gender,
            person.height,
            person.weight
        ]

        for field, value in zip(self.entries, values):
            self.entries[field].delete(0, END)
            self.entries[field].insert(0, str(value))

    # 상세 조회
    def detail_record(self):
        if not self.selected_id:
            messagebox.showwarning(
                "상세조회", "목록에서 조회할 사람을 선택해 주세요."
            )
            return

        person = self.manager.get_detail(self.selected_id)

        if person is None:
            return

        details = [
            "ID: " + person.id,
            "이름: " + person.name,
            "출생연도: " + str(person.birth_year),
            "성별: " + person.gender,
            "키: " + str(person.height) + "cm",
            "몸무게: " + str(person.weight) + "kg",
            "BMI: " + str(person.bmi),
            "비만도: " + person.status
        ]

        self.table.delete(*self.table.get_children())
        self.table["columns"] = ("detail",)
        self.table.heading("detail", text="건강정보 상세조회")
        self.table.column("detail", width=600, anchor="w")

        for i, detail in enumerate(details):
            self.table.insert(
                "", END, iid="detail_" + str(i), values=(detail,)
            )

    # 건강정보 수정
    def update_record(self):
        if not self.selected_id:
            messagebox.showwarning(
                "수정", "수정할 사람을 선택해 주세요."
            )
            return

        try:
            name, birth, gender, height, weight = self.get_input()

            success, message = self.manager.update_record(
                self.selected_id,
                name=name,
                birth_year=birth,
                gender=gender,
                height=height,
                weight=weight
            )

            if success:
                self.manager.save_json()
                self.show_records()
                self.clear_input()
                messagebox.showinfo("수정", message)
            else:
                messagebox.showwarning("수정", message)

        except ValueError as error:
            messagebox.showerror("입력 오류", str(error))

    # 건강정보 삭제
    def delete_record(self):
        if not self.selected_id:
            messagebox.showwarning(
                "삭제", "삭제할 사람을 선택해 주세요."
            )
            return

        if messagebox.askyesno(
            "삭제 확인", "선택한 정보를 삭제할까요?"
        ):
            if self.manager.delete_record(self.selected_id):
                self.manager.save_json()
                self.show_records()
                self.clear_input()
                messagebox.showinfo(
                    "삭제", "건강정보를 삭제했습니다."
                )
            else:
                messagebox.showwarning(
                    "삭제", "삭제할 정보를 찾을 수 없습니다."
                )

    # 건강정보 통계
    def show_statistics(self):
        records = self.manager.get_record()

        if not records:
            messagebox.showinfo("통계", "등록된 건강정보가 없습니다.")
            return

        heights = [p.height for p in records]
        weights = [p.weight for p in records]
        bmis = [p.bmi for p in records]

        # 전체 데이터의 평균과 표준편차 계산
        stats = [
            ("등록 인원수", len(records)),
            ("평균 키(cm)", round(statistics.mean(heights), 2)),
            ("키 표준편차", round(statistics.pstdev(heights), 2)),
            ("평균 몸무게(kg)", round(statistics.mean(weights), 2)),
            ("몸무게 표준편차", round(statistics.pstdev(weights), 2)),
            ("평균 BMI", round(statistics.mean(bmis), 2)),
            ("BMI 표준편차", round(statistics.pstdev(bmis), 2))
        ]

        self.selected_id = None
        self.table.delete(*self.table.get_children())
        self.table["columns"] = ("item", "value")

        self.table.heading("item", text="통계 항목")
        self.table.heading("value", text="결과")

        self.table.column("item", width=250, anchor="center")
        self.table.column("value", width=250, anchor="center")

        for i, (item, value) in enumerate(stats):
            self.table.insert(
                "", END, iid="stat_" + str(i),
                values=(item, value)
            )

    # 입력칸 비우기
    def clear_input(self):
        for entry in self.entries.values():
            entry.delete(0, END)

        self.selected_id = None


if __name__ == "__main__":
    window = Tk()
    app = HealthGUI(window)
    window.mainloop()
