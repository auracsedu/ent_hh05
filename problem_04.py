"""
문제 4. 수강신청 시스템 (객체를 담는 객체)

과목과 학생을 모두 들고 신청을 처리하는 클래스 Registrar 를 작성하세요.
Course 와 Student 는 문제 1~2 의 답으로 **완성되어 있습니다. 고치지 마세요.**
Registrar 는 **스스로 등록을 처리하지 않고** 과목과 학생에게 일을 시킵니다.

    Registrar()
        courses    {과목 코드: Course} 딕셔너리. 넣은 순서가 유지됩니다.
        students   {학번: Student} 딕셔너리. 넣은 순서가 유지됩니다.

    add_course(course)    과목을 넣습니다. 같은 코드가 이미 있으면 아무것도 하지
                          않고 False, 넣었으면 True.
    add_student(student)  학생을 넣습니다. 같은 학번이 이미 있으면 False.
    find(code)            그 코드의 Course. 없으면 None.
    apply(student, code)  code 과목이 없으면 "없음".
                          있으면 student.register(course) 의 결과를 그대로
                          돌려줍니다.
    cancel(student, code) code 과목이 없으면 False.
                          있으면 student.drop(course) 의 결과를 돌려줍니다.
    open_seats()          {과목 코드: 남은 자리} 딕셔너리. 과목을 넣은 순서.
    report()              과목마다 한 줄씩, 마지막에 학생 수 한 줄. 줄 사이는
                          "\\n" 이고 끝에 줄바꿈은 없습니다.

                              {코드} {이름} {등록인원}/{정원} 대기 {대기인원}명
                              ...
                              학생 {학생 수}명

                          과목이 하나도 없으면 "학생 {학생 수}명" 한 줄뿐입니다.

예시
    r = Registrar()
    ds = Course("CS101", "자료구조", 2, 3)
    al = Course("CS102", "알고리즘", 1, 3)
    r.add_course(ds)          -> True
    r.add_course(ds)          -> False
    r.add_course(al)          -> True

    a = Student("김하나")
    r.add_student(a)          -> True

    r.apply(a, "CS101")       -> "등록"
    r.apply(a, "CS101")       -> "중복"
    r.apply(a, "NONE999")     -> "없음"
    r.open_seats()            -> {"CS101": 1, "CS102": 1}

    print(r.report())
    CS101 자료구조 1/2 대기 0명
    CS102 알고리즘 0/1 대기 0명
    학생 1명

힌트
    - 딕셔너리에 그 키가 있는지는 code in self.courses 로 봅니다.
    - report() 의 줄들은 리스트에 모았다가 "\\n".join(줄들) 로 이으세요.
"""

from typing import Dict, List, Optional


class Course:
    """완성된 코드입니다. 고치지 마세요."""

    def __init__(self, code: str, title: str, capacity: int, credits: int):
        self.code = code
        self.title = title
        self.capacity = capacity
        self.credits = credits
        self.students: List[str] = []
        self.waitlist: List[str] = []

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

    def drop(self, sid: str) -> bool:
        if sid in self.students:
            self.students.remove(sid)
            if self.waitlist:
                self.students.append(self.waitlist.pop(0))
            return True
        if sid in self.waitlist:
            self.waitlist.remove(sid)
            return True
        return False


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

    def register(self, course: Course) -> str:
        if course.code in self.codes():
            return "중복"
        if self.total_credits() + course.credits > self.limit:
            return "초과"
        result = course.enroll(self.id)
        if result == "등록":
            self.courses.append(course)
        return result

    def drop(self, course: Course) -> bool:
        dropped = course.drop(self.id)
        if dropped and course in self.courses:
            self.courses.remove(course)
        return dropped


class Registrar:
    def __init__(self):
        raise NotImplementedError

    def add_course(self, course: Course) -> bool:
        raise NotImplementedError

    def add_student(self, student: Student) -> bool:
        raise NotImplementedError

    def find(self, code: str) -> Optional[Course]:
        raise NotImplementedError

    def apply(self, student: Student, code: str) -> str:
        raise NotImplementedError

    def cancel(self, student: Student, code: str) -> bool:
        raise NotImplementedError

    def open_seats(self) -> Dict[str, int]:
        raise NotImplementedError

    def report(self) -> str:
        raise NotImplementedError
