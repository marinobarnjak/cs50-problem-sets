import pytest
from seasons import convert
def test_today_is_zero():
    import datetime
    danas = datetime.date.today().isoformat()
    assert convert(danas) == "Zero minutes"

def test_invalid_date():
    with pytest.raises(ValueError):
        convert("01-01-2000")
