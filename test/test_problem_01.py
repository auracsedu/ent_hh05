import pytest

from problem_01 import Course


def test_new_course():
    c = Course("CS101", "자료구조", 2)
    assert (c.code, c.title, c.capacity) == ("CS101", "자료구조", 2)
    assert c.students == []
    assert c.waitlist == []
    assert c.is_full() is False
    assert c.seats_left() == 2


def test_enroll_until_full():
    c = Course("CS101", "자료구조", 2)
    assert c.enroll("2026001") == "등록"
    assert c.enroll("2026002") == "등록"
    assert c.is_full() is True
    assert c.seats_left() == 0
    assert c.students == ["2026001", "2026002"]


def test_waitlist():
    c = Course("CS101", "자료구조", 2)
    c.enroll("2026001")
    c.enroll("2026002")
    assert c.enroll("2026003") == "대기"
    assert c.waitlist == ["2026003"]
    assert c.students == ["2026001", "2026002"]


def test_duplicate_in_students():
    c = Course("CS101", "자료구조", 2)
    c.enroll("2026001")
    assert c.enroll("2026001") == "중복"
    assert c.students == ["2026001"]


def test_duplicate_in_waitlist():
    c = Course("CS101", "자료구조", 1)
    c.enroll("2026001")
    c.enroll("2026002")
    assert c.enroll("2026002") == "중복"
    assert c.waitlist == ["2026002"]


def test_zero_capacity():
    c = Course("X", "정원 0", 0)
    assert c.is_full() is True
    assert c.seats_left() == 0
    assert c.enroll("2026001") == "대기"


def test_drop_promotes_the_first_waiter():
    c = Course("CS101", "자료구조", 2)
    for sid in ["2026001", "2026002", "2026003", "2026004"]:
        c.enroll(sid)
    assert c.drop("2026001") is True
    assert c.students == ["2026002", "2026003"]
    assert c.waitlist == ["2026004"]


def test_drop_from_waitlist_does_not_promote():
    c = Course("CS101", "자료구조", 1)
    for sid in ["2026001", "2026002", "2026003"]:
        c.enroll(sid)
    assert c.drop("2026002") is True
    assert c.students == ["2026001"]
    assert c.waitlist == ["2026003"]


def test_drop_unknown():
    c = Course("CS101", "자료구조", 1)
    c.enroll("2026001")
    assert c.drop("2026999") is False
    assert c.students == ["2026001"]


def test_drop_with_empty_waitlist():
    c = Course("CS101", "자료구조", 2)
    c.enroll("2026001")
    assert c.drop("2026001") is True
    assert c.students == []
    assert c.seats_left() == 2


def test_enroll_again_after_drop():
    c = Course("CS101", "자료구조", 1)
    c.enroll("2026001")
    c.drop("2026001")
    assert c.enroll("2026001") == "등록"
