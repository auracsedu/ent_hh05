"""
문제 1. 과목과 대기열 (클래스와 인스턴스 메서드)

이번 주 소재는 수강신청입니다. 과목, 학생, 신청 시스템을 클래스로 만듭니다.

과목 하나를 나타내는 클래스 Course 를 작성하세요.

    Course(code, title, capacity)
        code       과목 코드 ("CS101")
        title      과목 이름
        capacity   정원 (0 이상의 정수)
        students   등록된 학생의 학번 리스트. 등록된 순서. 처음에는 빈 리스트.
        waitlist   대기 중인 학생의 학번 리스트. 대기한 순서. 처음에는 빈 리스트.

    is_full()        등록 인원이 정원에 찼으면 True
    seats_left()     남은 자리 수. 정원을 넘길 일은 없지만 음수가 되면 안 됩니다.
    enroll(sid)      학번 sid 를 신청 처리하고, 결과를 문자열로 돌려줍니다.
                       - 이미 students 나 waitlist 에 있으면 아무것도 바꾸지 않고
                         "중복"
                       - 자리가 남았으면 students 에 넣고 "등록"
                       - 꽉 찼으면 waitlist 에 넣고 "대기"
    drop(sid)        학번 sid 를 뺍니다. 뺐으면 True, 그 학번이 없으면 False.
                       - students 에서 빠지면, 대기자가 있을 때 **맨 앞 한 명**이
                         students 로 올라갑니다. (자동 승급)
                       - waitlist 에서 빠질 때는 승급이 일어나지 않습니다.

예시
    c = Course("CS101", "자료구조", 2)
    c.enroll("2026001")   -> "등록"
    c.enroll("2026002")   -> "등록"
    c.is_full()           -> True
    c.seats_left()        -> 0
    c.enroll("2026003")   -> "대기"
    c.enroll("2026001")   -> "중복"
    c.enroll("2026003")   -> "중복"   (대기 중인 학생도 중복입니다)
    c.students            -> ["2026001", "2026002"]
    c.waitlist            -> ["2026003"]

    c.drop("2026001")     -> True
    c.students            -> ["2026002", "2026003"]   (대기자가 올라옴)
    c.waitlist            -> []
    c.drop("2026001")     -> False

    full = Course("X", "정원 0", 0)
    full.enroll("2026001")   -> "대기"

힌트
    - 리스트에서 값 빼기는 list.remove(값), 맨 앞 빼기는 list.pop(0) 입니다.
    - drop 은 "students 에 있나 / waitlist 에 있나 / 둘 다 아닌가" 세 갈래입니다.
"""

from typing import List


class Course:
    def __init__(self, code: str, title: str, capacity: int):
        raise NotImplementedError

    def is_full(self) -> bool:
        raise NotImplementedError

    def seats_left(self) -> int:
        raise NotImplementedError

    def enroll(self, sid: str) -> str:
        raise NotImplementedError

    def drop(self, sid: str) -> bool:
        raise NotImplementedError
