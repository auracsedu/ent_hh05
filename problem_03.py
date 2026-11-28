"""
문제 3. 과목 목록과 학번 검사 (@classmethod 와 @staticmethod)

학사 시스템에서 내려받은 과목 목록 파일을 읽어 Course 를 만들고, 학번이 올바른지
검사하려고 합니다. 아래 두 클래스에 메서드를 추가하세요. __init__ 두 개는
완성되어 있습니다.

Course.is_valid_code(code)                     [정적 메서드]
    과목 코드가 규칙에 맞으면 True. 규칙은 "알파벳 대문자 2~4 글자 + 숫자 3 글자"
    입니다. 소문자나 한글이 섞이면 False 입니다.
        "CS101" -> True, "MATH101" -> True, "cs101" -> False, "C101" -> False,
        "CSEEE101" -> False, "CS10" -> False

Course.from_line(s)                            [클래스 메서드]
    "CS101, 자료구조, 30, 3" 꼴의 한 줄로 Course 를 만들어 돌려줍니다.
    다음 중 하나라도 어긋나면 None 을 돌려줍니다.
        · 쉼표로 나눈 조각이 네 개가 아님 (조각 앞뒤 공백은 버립니다)
        · 과목 코드가 규칙에 안 맞음
        · 과목 이름이 빈 문자열
        · 정원 자리가 숫자로만 되어 있지 않음
        · 학점 자리가 숫자로만 되어 있지 않거나, 0 임

Course.from_text(text)                         [클래스 메서드]
    여러 줄 문자열을 받아 Course 리스트를 돌려줍니다. None 이 나온 줄(빈 줄,
    깨진 줄)은 건너뜁니다.

Student.is_valid_id(sid)                       [정적 메서드]
    학번이 "2026" 으로 시작하고 그 뒤가 숫자 세 글자이면 True. 전체 길이는 7 입니다.
        "2026001" -> True, "2025001" -> False, "202601" -> False, "2026ABC" -> False

Student.from_roster(text)                      [클래스 메서드]
    "2026001,김하나" 꼴의 줄이 여러 개 있는 문자열을 받아 Student 리스트를
    돌려줍니다.
        · 조각이 두 개가 아니거나, 학번이 규칙에 안 맞거나, 이름이 비면 건너뜁니다.
        · 만들어진 학생의 id 는 **파일에 적힌 학번을 그대로** 씁니다.
          (문제 2처럼 번호를 새로 매기지 않습니다)

예시
    c = Course.from_line("CS101, 자료구조, 30, 3")
    c.code, c.title, c.capacity, c.credits  -> "CS101", "자료구조", 30, 3

    Course.from_line("cs101,자료구조,30,3")   -> None
    Course.from_line("CS101,,30,3")           -> None
    Course.from_line("CS101,자료구조,삼십,3") -> None
    Course.from_line("CS101,자료구조,30,0")   -> None
    Course.from_line("CS101,자료구조,30")     -> None

    text = '''CS101,자료구조,30,3
    깨진 줄
    MATH101,미적분,100,3'''
    [c.code for c in Course.from_text(text)]  -> ["CS101", "MATH101"]

    [s.id for s in Student.from_roster("2026001,김하나\\nx\\n2026002,이두리")]
        -> ["2026001", "2026002"]

힌트
    - 알파벳 부분과 숫자 부분을 나누려면, 앞에서부터 "A"~"Z" 인 글자가 몇 개인지
      세고 거기서 자르면 됩니다.
    - 정적 메서드는 self 도 cls 도 받지 않습니다. 클래스 메서드는 cls 를 받고
      cls(...) 로 새 객체를 만듭니다.
"""

from typing import List, Optional


class Course:
    """__init__ 은 완성되어 있습니다."""

    def __init__(self, code: str, title: str, capacity: int, credits: int):
        self.code = code
        self.title = title
        self.capacity = capacity
        self.credits = credits
        self.students: List[str] = []
        self.waitlist: List[str] = []

    @staticmethod
    def is_valid_code(code: str) -> bool:
        raise NotImplementedError

    @classmethod
    def from_line(cls, s: str) -> Optional["Course"]:
        raise NotImplementedError

    @classmethod
    def from_text(cls, text: str) -> List["Course"]:
        raise NotImplementedError


class Student:
    """__init__ 은 완성되어 있습니다."""

    def __init__(self, sid: str, name: str):
        self.id = sid
        self.name = name
        self.limit = 18
        self.courses: List[Course] = []

    @staticmethod
    def is_valid_id(sid: str) -> bool:
        raise NotImplementedError

    @classmethod
    def from_roster(cls, text: str) -> List["Student"]:
        raise NotImplementedError
