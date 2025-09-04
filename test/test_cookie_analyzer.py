import json
from pathlib import Path
from collections import defaultdict
from src.cookie_analyzer import most_active_cookies

def test_most_active_single_winner(tmp_path):
    p = tmp_path/"cookies.csv"
    p.write_text("\n".join([
        "cookie,timestamp",
        "A,2018-12-09T10:00:00+00:00",
        "B,2018-12-09T11:00:00+00:00",
        "B,2018-12-09T12:00:00+00:00",
        "C,2018-12-08T23:59:59+00:00",
    ]), encoding="utf-8")
    assert most_active_cookies(str(p), "2018-12-09") == ["B"]

def test_most_active_tie(tmp_path):
    # Two cookies appear with equal frequency
    p = tmp_path/"cookies.csv"
    p.write_text("\n".join([
        "cookie,timestamp",
        "X,2018-12-09T08:00:00+00:00",
        "Y,2018-12-09T09:00:00+00:00",
        "X,2018-12-09T10:00:00+00:00",
        "Y,2018-12-09T11:00:00+00:00",
    ]), encoding="utf-8")
    result = most_active_cookies(str(p), "2018-12-09")
    assert sorted(result) == ["X", "Y"]

def test_no_match_returns_empty(tmp_path):
    # Date not in file should return empty list
    p = tmp_path/"cookies.csv"
    p.write_text("\n".join([
        "cookie,timestamp",
        "X,2018-12-08T08:00:00+00:00"
    ]), encoding="utf-8")
    result = most_active_cookies(str(p), "2018-12-09")
    assert result == []

def test_multiple_dates_early_exit(tmp_path):
    # Ensure it stops after leaving the target date
    p = tmp_path/"cookies.csv"
    p.write_text("\n".join([
        "cookie,timestamp",
        "A,2018-12-09T10:00:00+00:00",
        "A,2018-12-09T09:00:00+00:00",
        "B,2018-12-08T08:00:00+00:00",
    ]), encoding="utf-8")
    result = most_active_cookies(str(p), "2018-12-09")
    assert result == ["A"]

def test_different_cookie_wins(tmp_path):
    # Confirm correct cookie is returned when it's most frequent
    p = tmp_path/"cookies.csv"
    p.write_text("\n".join([
        "cookie,timestamp",
        "A,2018-12-09T10:00:00+00:00",
        "B,2018-12-09T11:00:00+00:00",
        "B,2018-12-09T12:00:00+00:00",
    ]), encoding="utf-8")
    result = most_active_cookies(str(p), "2018-12-09")
    assert result == ["B"]

