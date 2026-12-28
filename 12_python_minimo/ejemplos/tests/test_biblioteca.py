from datetime import date, timedelta
from itertools import combinations, product
from pathlib import Path

def test_biblioteca():
    assert date(2028, 2, 28) + timedelta(days=1) == date(2028, 2, 29)
    assert Path("tests") / "casos.csv" == Path("tests/casos.csv")
    assert list(combinations("ABC", 2)) == [("A", "B"), ("A", "C"), ("B", "C")]
    assert len(list(product("AB", [1, 2, 3]))) == 6
