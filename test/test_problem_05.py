import pytest

from problem_05 import Course, Registrar, Student


@pytest.fixture(autouse=True)
def reset():
    Student.count = 0
    Student.max_credits = 18
    yield
    Student.count = 0
    Student.max_credits = 18


def setup():
    ds = Course("CS101", "자료구조", 1, 3, "월", 1)
    al = Course("CS102", "알고리즘", 5, 3, "월", 1)
    db = Course("CS103", "데이터베이스", 5, 3, "화", 2)
    a, b, c = Student("김하나"), Student("이두리"), Student("박세찬")
    return Registrar([ds, al, db], [a, b, c]), ds, al, db, a, b, c


def test_init_builds_dicts():
    r, ds, al, db, a, b, c = setup()
    assert list(r.courses) == ["CS101", "CS102", "CS103"]
    assert list(r.students) == ["2026001", "2026002", "2026003"]
    assert r.find("CS101") is ds
    assert r.find("NONE999") is None


def test_apply_missing_course():
    r, ds, al, db, a, b, c = setup()
    assert r.apply(a, "NONE999") == "없음"


def test_apply_and_duplicate():
    r, ds, al, db, a, b, c = setup()
    assert r.apply(a, "CS101") == "등록"
    assert r.apply(a, "CS101") == "중복"
    assert ds.students == ["2026001"]


def test_conflict():
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    assert r.apply(a, "CS102") == "충돌"
    assert al.students == []
    assert al.waitlist == []


def test_no_conflict_on_another_slot():
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    assert r.apply(a, "CS103") == "등록"


def test_waitlisted_course_does_not_block_the_slot():
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    assert r.apply(b, "CS101") == "대기"
    assert r.apply(b, "CS102") == "등록"


def test_over_limit():
    Student.max_credits = 3
    r, ds, al, db, a, b, c = setup()
    assert r.apply(a, "CS101") == "등록"
    assert r.apply(a, "CS103") == "초과"
    assert db.students == []


def test_check_order_conflict_before_limit():
    Student.max_credits = 3
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    assert r.apply(a, "CS102") == "충돌"


def test_cancel_registered():
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    assert r.cancel(a, "CS101") is True
    assert ds.students == []
    assert a.codes() == []


def test_cancel_does_not_promote():
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    r.apply(b, "CS101")
    assert r.cancel(a, "CS101") is True
    assert ds.students == []
    assert ds.waitlist == ["2026002"]


def test_cancel_waitlisted():
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    r.apply(b, "CS101")
    assert r.cancel(b, "CS101") is True
    assert ds.waitlist == []


def test_cancel_unknown():
    r, ds, al, db, a, b, c = setup()
    assert r.cancel(a, "CS101") is False
    assert r.cancel(a, "NONE999") is False


def test_expand_skips_a_conflicting_waiter():
    r, ds, al, db, a, b, c = setup()
    assert r.apply(a, "CS101") == "등록"
    assert r.apply(b, "CS101") == "대기"
    assert r.apply(b, "CS102") == "등록"
    assert r.apply(c, "CS101") == "대기"
    assert ds.waitlist == ["2026002", "2026003"]

    assert r.expand("CS101", 1) == ["2026003"]
    assert ds.students == ["2026001", "2026003"]
    assert ds.waitlist == ["2026002"]
    assert c.codes() == ["CS101"]
    assert ds.capacity == 2


def test_expand_promotes_in_order():
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    r.apply(b, "CS101")
    r.apply(c, "CS101")
    assert r.expand("CS101", 2) == ["2026002", "2026003"]
    assert ds.students == ["2026001", "2026002", "2026003"]
    assert ds.waitlist == []


def test_expand_stops_when_seats_run_out():
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    r.apply(b, "CS101")
    r.apply(c, "CS101")
    assert r.expand("CS101", 1) == ["2026002"]
    assert ds.waitlist == ["2026003"]


def test_expand_skips_over_limit_waiter():
    Student.max_credits = 3
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    r.apply(b, "CS101")
    r.apply(c, "CS101")
    b.courses.append(db)
    assert r.expand("CS101", 2) == ["2026003"]
    assert ds.waitlist == ["2026002"]


def test_expand_unknown_course():
    r, ds, al, db, a, b, c = setup()
    assert r.expand("NONE999", 1) == []


def test_expand_zero_or_negative():
    r, ds, al, db, a, b, c = setup()
    r.apply(a, "CS101")
    r.apply(b, "CS101")
    assert r.expand("CS101", 0) == []
    assert ds.capacity == 1
    assert r.expand("CS101", -3) == []
    assert ds.capacity == 1
    assert ds.waitlist == ["2026002"]


def test_expand_with_empty_waitlist():
    r, ds, al, db, a, b, c = setup()
    assert r.expand("CS101", 5) == []
    assert ds.capacity == 6
