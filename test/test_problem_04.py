import pytest

from problem_04 import Course, Registrar, Student


@pytest.fixture(autouse=True)
def reset():
    Student.count = 0
    Student.max_credits = 18
    yield
    Student.count = 0
    Student.max_credits = 18


def setup():
    r = Registrar()
    ds = Course("CS101", "자료구조", 2, 3)
    al = Course("CS102", "알고리즘", 1, 3)
    r.add_course(ds)
    r.add_course(al)
    a = Student("김하나")
    r.add_student(a)
    return r, ds, al, a


def test_empty_registrar():
    r = Registrar()
    assert r.courses == {}
    assert r.students == {}
    assert r.open_seats() == {}
    assert r.find("CS101") is None
    assert r.report() == "학생 0명"


def test_add_course_rejects_duplicates():
    r = Registrar()
    ds = Course("CS101", "자료구조", 2, 3)
    assert r.add_course(ds) is True
    assert r.add_course(ds) is False
    assert r.add_course(Course("CS101", "다른 이름", 5, 3)) is False
    assert len(r.courses) == 1


def test_add_student_rejects_duplicates():
    r = Registrar()
    a = Student("김하나")
    assert r.add_student(a) is True
    assert r.add_student(a) is False
    assert len(r.students) == 1


def test_find():
    r, ds, al, a = setup()
    assert r.find("CS101") is ds
    assert r.find("NONE999") is None


def test_apply():
    r, ds, al, a = setup()
    assert r.apply(a, "CS101") == "등록"
    assert r.apply(a, "CS101") == "중복"
    assert r.apply(a, "NONE999") == "없음"
    assert ds.students == ["2026001"]


def test_apply_waitlist():
    r, ds, al, a = setup()
    b = Student("이두리")
    r.add_student(b)
    assert r.apply(a, "CS102") == "등록"
    assert r.apply(b, "CS102") == "대기"


def test_apply_over_limit():
    Student.max_credits = 3
    r, ds, al, a = setup()
    assert r.apply(a, "CS101") == "등록"
    assert r.apply(a, "CS102") == "초과"


def test_cancel():
    r, ds, al, a = setup()
    r.apply(a, "CS101")
    assert r.cancel(a, "CS101") is True
    assert ds.students == []
    assert r.cancel(a, "CS101") is False
    assert r.cancel(a, "NONE999") is False


def test_open_seats():
    r, ds, al, a = setup()
    assert r.open_seats() == {"CS101": 2, "CS102": 1}
    r.apply(a, "CS101")
    assert r.open_seats() == {"CS101": 1, "CS102": 1}


def test_report():
    r, ds, al, a = setup()
    r.apply(a, "CS101")
    assert r.report() == (
        "CS101 자료구조 1/2 대기 0명\n"
        "CS102 알고리즘 0/1 대기 0명\n"
        "학생 1명"
    )


def test_report_with_waitlist():
    r, ds, al, a = setup()
    b = Student("이두리")
    r.add_student(b)
    r.apply(a, "CS102")
    r.apply(b, "CS102")
    assert r.report() == (
        "CS101 자료구조 0/2 대기 0명\n"
        "CS102 알고리즘 1/1 대기 1명\n"
        "학생 2명"
    )


def test_report_keeps_insertion_order():
    r = Registrar()
    r.add_course(Course("ZZ999", "나중", 1, 3))
    r.add_course(Course("AA111", "먼저", 1, 3))
    assert r.report().splitlines()[0].startswith("ZZ999")
