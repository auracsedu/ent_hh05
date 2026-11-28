import pytest

from problem_02 import Course, Student


@pytest.fixture(autouse=True)
def reset():
    Student.count = 0
    Student.max_credits = 18
    yield
    Student.count = 0
    Student.max_credits = 18


def test_ids():
    a = Student("김하나")
    b = Student("이두리")
    assert a.id == "2026001"
    assert b.id == "2026002"
    assert Student.count == 2


def test_id_pads_to_three_digits():
    for _ in range(11):
        last = Student("아무개")
    assert last.id == "2026011"


def test_new_student():
    a = Student("김하나")
    assert a.name == "김하나"
    assert a.limit == 18
    assert a.courses == []
    assert a.total_credits() == 0
    assert a.codes() == []


def test_limit_is_copied_at_creation():
    a = Student("김하나")
    Student.max_credits = 21
    b = Student("이두리")
    assert a.limit == 18
    assert b.limit == 21


def test_register():
    a = Student("김하나")
    ds = Course("CS101", "자료구조", 2, 3)
    assert a.register(ds) == "등록"
    assert a.codes() == ["CS101"]
    assert a.total_credits() == 3
    assert ds.students == ["2026001"]


def test_register_duplicate():
    a = Student("김하나")
    ds = Course("CS101", "자료구조", 2, 3)
    a.register(ds)
    assert a.register(ds) == "중복"
    assert a.codes() == ["CS101"]
    assert ds.students == ["2026001"]


def test_register_over_limit_does_not_touch_the_course():
    Student.max_credits = 3
    a = Student("김하나")
    ds = Course("CS101", "자료구조", 2, 3)
    al = Course("CS102", "알고리즘", 2, 3)
    assert a.register(ds) == "등록"
    assert a.register(al) == "초과"
    assert al.students == []
    assert al.waitlist == []
    assert a.total_credits() == 3


def test_exactly_at_limit_is_allowed():
    Student.max_credits = 6
    a = Student("김하나")
    assert a.register(Course("CS101", "자료구조", 2, 3)) == "등록"
    assert a.register(Course("CS102", "알고리즘", 2, 3)) == "등록"
    assert a.total_credits() == 6


def test_waitlisted_course_is_not_counted():
    a = Student("김하나")
    b = Student("이두리")
    al = Course("CS102", "알고리즘", 1, 3)
    assert a.register(al) == "등록"
    assert b.register(al) == "대기"
    assert b.codes() == []
    assert b.total_credits() == 0
    assert al.waitlist == ["2026002"]


def test_drop():
    a = Student("김하나")
    ds = Course("CS101", "자료구조", 2, 3)
    a.register(ds)
    assert a.drop(ds) is True
    assert a.codes() == []
    assert ds.students == []


def test_drop_what_was_not_registered():
    a = Student("김하나")
    ds = Course("CS101", "자료구조", 2, 3)
    assert a.drop(ds) is False


def test_drop_a_waitlisted_course():
    a = Student("김하나")
    b = Student("이두리")
    al = Course("CS102", "알고리즘", 1, 3)
    a.register(al)
    b.register(al)
    assert b.drop(al) is True
    assert al.waitlist == []
