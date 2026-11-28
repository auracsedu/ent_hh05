"""
[도전] 문제 5. 시간표 충돌과 증원 (종합)

과목에 요일과 교시가 붙었습니다. 같은 시간에 두 과목을 들을 수는 없습니다.
Course 와 Student 는 **완성되어 있습니다. 고치지 마세요.** 둘 다 문제 1~2 에
시간 관련 기능이 더해진 것입니다.

    Course(code, title, capacity, credits, day, period)
        day      요일 문자열 ("월", "화", …)
        period   교시 (정수). 한 과목은 한 시간만 씁니다.
        slot()   (day, period) 튜플
    Student
        timetable()        {(요일, 교시): 과목 코드}. 등록이 확정된 과목만.
        conflicts(course)  그 시간에 이미 다른 과목이 있으면 True

이 둘을 들고 신청을 처리하는 클래스 Registrar 를 작성하세요.

    Registrar(courses, students)
        Course 리스트와 Student 리스트를 받아 각각 딕셔너리로 들고 있습니다.
            courses    {과목 코드: Course}   (받은 순서)
            students   {학번: Student}       (받은 순서)

    find(code)
        그 코드의 Course. 없으면 None.

    apply(student, code)
        아래 **순서대로** 검사해서 결과 문자열을 돌려줍니다. 앞의 검사에 걸리면
        과목과 학생 중 아무것도 바뀌지 않아야 합니다.
            1) 그 코드의 과목이 없으면            -> "없음"
            2) 학생이 이미 등록한 과목이면        -> "중복"
            3) 그 시간에 다른 과목이 있으면       -> "충돌"
            4) 학점 한도를 넘으면                 -> "초과"
            5) 그 밖에는 course.enroll 의 결과("등록" 또는 "대기")를 그대로.
               "등록" 일 때만 학생의 courses 에 넣습니다.
        (주의: 대기 중인 과목은 시간표를 차지하지 않습니다. 그래서 같은 시간의
         다른 과목을 대기 거는 것은 막지 않습니다.)

    cancel(student, code)
        과목이 없으면 False. 있으면 그 과목에서 학생을 빼고(대기 중이었어도 뺍니다)
        학생의 courses 에서도 빼낸 뒤 True. 과목에 그 학번이 없으면 False.
        **자동 승급은 일어나지 않습니다.** 자리는 expand 로만 채웁니다.

    expand(code, n)
        정원을 n 만큼 늘리고, 대기열 앞에서부터 자리가 차는 데까지 승급시킵니다.
        승급한 학번을 승급한 순서대로 담은 리스트를 돌려줍니다.
            - 과목이 없거나 n 이 0 이하이면 정원을 바꾸지 말고 빈 리스트.
            - 대기자를 앞에서부터 한 명씩 봅니다. 그 학생이 지금 시간표와
              충돌하거나 학점 한도를 넘으면 **승급시키지 않고 대기열에 그대로
              남겨 둔 채** 다음 사람을 봅니다.
            - 승급하면 그 학생의 courses 에도 넣습니다.
            - 자리가 다 차면 멈춥니다.

예시
    ds = Course("CS101", "자료구조", 1, 3, "월", 1)
    al = Course("CS102", "알고리즘", 5, 3, "월", 1)   # CS101 과 같은 시간
    a, b, c = Student("김하나"), Student("이두리"), Student("박세찬")
    r = Registrar([ds, al], [a, b, c])

    r.apply(a, "CS101")    -> "등록"
    r.apply(a, "CS102")    -> "충돌"      (월 1교시가 이미 참)
    r.apply(b, "CS101")    -> "대기"      (정원 1명이 참)
    r.apply(b, "CS102")    -> "등록"      (대기는 시간표를 차지하지 않음)
    r.apply(c, "CS101")    -> "대기"

    ds.waitlist            -> ["2026002", "2026003"]
    r.expand("CS101", 1)   -> ["2026003"]
        (이두리는 CS102 로 월 1교시가 이미 차서 승급되지 않고 대기열에 남습니다.
         박세찬이 대신 올라갑니다.)
    ds.students            -> ["2026001", "2026003"]
    ds.waitlist            -> ["2026002"]

힌트
    - 대기열을 돌면서 거기서 원소를 지우면 순서가 꼬입니다. 지울 사람을 따로
      모아 두었다가 반복이 끝난 뒤 지우거나, list(course.waitlist) 처럼 복사본을
      돌리세요.
    - 승급은 "대기열에서 빼고 students 에 넣고 학생 courses 에 넣기" 세 가지가
      한 묶음입니다. 세 가지가 모두 일어나는지 확인하세요.
"""

from typing import Dict, List, Optional, Tuple


class Course:
    """완성된 코드입니다. 고치지 마세요."""

    def __init__(self, code: str, title: str, capacity: int, credits: int, day: str, period: int):
        self.code = code
        self.title = title
        self.capacity = capacity
        self.credits = credits
        self.day = day
        self.period = period
        self.students: List[str] = []
        self.waitlist: List[str] = []

    def slot(self) -> Tuple[str, int]:
        return (self.day, self.period)

    def is_full(self) -> bool:
        return len(self.students) >= self.capacity

    def seats_left(self) -> int:
        return max(0, self.capacity - len(self.students))

    def enroll(self, sid: str) -> str:
        if sid in self.students or sid in self.waitlist:
            return "중복"
        if self.is_full():
            self.waitlist.append(sid)
            return "대기"
        self.students.append(sid)
        return "등록"


class Student:
    """완성된 코드입니다. 고치지 마세요."""

    count = 0
    max_credits = 18

    def __init__(self, name: str):
        Student.count += 1
        self.id = f"2026{Student.count:03d}"
        self.name = name
        self.limit = Student.max_credits
        self.courses: List[Course] = []

    def total_credits(self) -> int:
        return sum(c.credits for c in self.courses)

    def codes(self) -> List[str]:
        return [c.code for c in self.courses]

    def timetable(self) -> Dict[Tuple[str, int], str]:
        return {c.slot(): c.code for c in self.courses}

    def conflicts(self, course: Course) -> bool:
        return course.slot() in self.timetable()


class Registrar:
    def __init__(self, courses: List[Course], students: List[Student]):
        raise NotImplementedError

    def find(self, code: str) -> Optional[Course]:
        raise NotImplementedError

    def apply(self, student: Student, code: str) -> str:
        raise NotImplementedError

    def cancel(self, student: Student, code: str) -> bool:
        raise NotImplementedError

    def expand(self, code: str, n: int) -> List[str]:
        raise NotImplementedError
