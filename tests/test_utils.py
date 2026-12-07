import pytest

from app.utils import normalize_text, paginate, parse_due_date


def test_normalize_text_removes_accents():
    assert normalize_text("Réunion Été") == "reunion ete"


def test_paginate_first_page():
    result = paginate(list(range(45)), page=1, size=20)
    assert result["items"] == list(range(20))
    assert result["pages"] == 3


def test_paginate_last_page():
    assert paginate(list(range(45)), page=3, size=20)["items"] == list(range(40, 45))


def test_paginate_rejects_page_zero():
    with pytest.raises(ValueError):
        paginate([1, 2, 3], page=0)


def test_parse_due_date_french_format():
    assert parse_due_date("01/12/2026") == "2026-12-01"


def test_parse_due_date_empty():
    assert parse_due_date(None) is None
    assert parse_due_date("") is None
