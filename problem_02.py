"""
문제 2. 학생과 학점 (클래스 변수 + 다른 객체를 받는 메서드)

학생 한 명을 나타내는 클래스 Student 를 작성하세요. 아래 Course 는 문제 1의 답에
학점 credits 속성이 더해진 것으로, **완성되어 있습니다. 고치지 마세요.**

클래스 변수 두 개를 씁니다.

    Student.count         지금까지 만들어진 학생 수. 처음에는 0.
    Student.max_credits   기본 최대 학점. 처음에는 18.

    Student(name)
        name       이름
        id         학번. 가입 순서대로 "2026001", "2026002", … 꼴.
                   (2026 뒤에 세 자리, 빈 자리는 0 으로 채웁니다)
        limit      이 학생의 최대 학점. **만들어지는 순간의**
                   Student.max_credits 값을 가져옵니다.
        courses    등록이 **확정된** Course 객체 리스트. 등록 순서.
                   대기는 여기에 넣지 않습니다.

    total_credits()    courses 의 학점 합
    codes()            courses 의 과목 코드 리스트 (등록 순서)
    register(course)   과목을 신청하고 결과 문자열을 돌려줍니다. 검사 순서가
                       중요합니다.
                         1) 이미 등록한 과목(코드가 같은 것)이면 과목을 건드리지
                            않고 "중복"
                         2) 지금 학점 + 이 과목 학점 이 limit 을 넘으면 과목을
                            건드리지 않고 "초과"
                         3) 아니면 course.enroll(self.id) 을 부르고, 그 결과를
                            그대로 돌려줍니다. 결과가 "등록" 일 때만 courses 에
                            넣습니다. ("대기" 는 넣지 않습니다)
    drop(course)       course.drop(self.id) 을 부릅니다. 결과가 True 이고 그 과목이
                       courses 에 있으면 빼냅니다. 돌려주는 값은 course.drop 의
                       결과입니다.

예시
    Student.count = 0
    a = Student("김하나")
    b = Student("이두리")
    a.id, b.id            -> "2026001", "2026002"
    a.limit               -> 18

    ds = Course("CS101", "자료구조", 2, 3)
    al = Course("CS102", "알고리즘", 1, 3)

    a.register(ds)        -> "등록"
    a.register(ds)        -> "중복"
    a.total_credits()     -> 3
    a.codes()             -> ["CS101"]

    b.register(al)        -> "등록"
    c = Student("박세찬")
    c.register(al)        -> "대기"
    c.codes()             -> []          (대기는 courses 에 넣지 않습니다)
    c.total_credits()     -> 0

    a.drop(ds)            -> True
    a.codes()             -> []

힌트
    - 학번 세 자리 채우기는 f"2026{Student.count:03d}" 입니다.
    - limit 은 인스턴스 변수입니다. self.limit 에 복사해 두면, 나중에
      Student.max_credits 가 바뀌어도 이미 만들어진 학생은 영향을 받지 않습니다.
    - 1) 과 2) 를 course.enroll 보다 **먼저** 해야 합니다. 순서가 바뀌면 학점을
      넘겼는데 과목 쪽에는 등록이 되어 버립니다.
"""

from typing import List


class Course:
    """완성된 코드입니다. 고치지 마세요. (문제 1 + 학점 credits)"""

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
    count = 0
    max_credits = 18

    def __init__(self, name: str):
        raise NotImplementedError

    def total_credits(self) -> int:
        raise NotImplementedError

    def codes(self) -> List[str]:
        raise NotImplementedError

    def register(self, course: Course) -> str:
        raise NotImplementedError

    def drop(self, course: Course) -> bool:
        raise NotImplementedError
