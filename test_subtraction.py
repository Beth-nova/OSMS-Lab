from subtraction import subtract


def test_subtract():
    assert subtract(10, 5) == 5


def test_subtract_negative():
    assert subtract(5, 10) == -5


def test_subtract_zero():
    assert subtract(8, 0) == 8
