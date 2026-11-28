import pytest

from problem_03 import Course, Student


@pytest.mark.parametrize(
    "code, expected",
    [
        ("CS101", True),
        ("MATH101", True),
        ("AB000", True),
        ("ABCD999", True),
        ("cs101", False),
        ("C101", False),
        ("ABCDE101", False),
        ("CS10", False),
        ("CS1010", False),
        ("CS", False),
        ("101", False),
        ("", False),
        ("CS10A", False),
        ("가나101", False),
    ],
)
def test_is_valid_code(code, expected):
    assert Course.is_valid_code(code) is expected


def test_from_line():
    c = Course.from_line("CS101, 자료구조, 30, 3")
    assert isinstance(c, Course)
    assert (c.code, c.title, c.capacity, c.credits) == ("CS101", "자료구조", 30, 3)
    assert c.students == []


def test_from_line_without_spaces():
    c = Course.from_line("MATH101,미적분,100,3")
    assert (c.code, c.capacity) == ("MATH101", 100)


@pytest.mark.parametrize(
    "line",
    [
        "cs101,자료구조,30,3",
        "CS101,,30,3",
        "CS101,   ,30,3",
        "CS101,자료구조,삼십,3",
        "CS101,자료구조,30,영",
        "CS101,자료구조,30,0",
        "CS101,자료구조,30",
        "CS101,자료구조,30,3,덤",
        "",
        "아무 글자",
    ],
)
def test_from_line_broken(line):
    assert Course.from_line(line) is None


def test_capacity_zero_is_allowed():
    c = Course.from_line("CS101,자료구조,0,3")
    assert c is not None
    assert c.capacity == 0


def test_from_text():
    text = "CS101,자료구조,30,3\n깨진 줄\nMATH101,미적분,100,3"
    courses = Course.from_text(text)
    assert [c.code for c in courses] == ["CS101", "MATH101"]


def test_from_text_blank_lines():
    assert Course.from_text("\n\n") == []


def test_from_text_empty():
    assert Course.from_text("") == []


@pytest.mark.parametrize(
    "sid, expected",
    [
        ("2026001", True),
        ("2026999", True),
        ("2025001", False),
        ("202601", False),
        ("20260012", False),
        ("2026ABC", False),
        ("", False),
        ("2026", False),
    ],
)
def test_is_valid_id(sid, expected):
    assert Student.is_valid_id(sid) is expected


def test_from_roster():
    students = Student.from_roster("2026001,김하나\nx\n2026002,이두리")
    assert [s.id for s in students] == ["2026001", "2026002"]
    assert [s.name for s in students] == ["김하나", "이두리"]
    assert students[0].courses == []


def test_from_roster_skips_bad_ids():
    students = Student.from_roster("2025001,옛날\n2026003,박세찬\n2026004,")
    assert [s.id for s in students] == ["2026003"]


def test_from_roster_empty():
    assert Student.from_roster("") == []
