from jawiki import skkdict


def test_merge_skkdict():
    assert skkdict.merge_skkdict([{"a": ["b"], "c": ["d"]}, {"c": ["f"], "d": ["3"]}]) == {"a": ["b"], "c": ["d", "f"], "d": ["3"]}


def test_escape_candidate():
    assert skkdict.escape_candidate("東京") == "東京"
    assert skkdict.escape_candidate("CHAOS;HEAD") == r'(concat "CHAOS\073HEAD")'
    assert skkdict.escape_candidate("AC/DC") == r'(concat "AC\057DC")'


def test_write_and_parse_skkdict(tmp_path):
    path = tmp_path / "SKK-JISYO.test"
    dictionary = {"てすと": ["CHAOS;HEAD", "AC/DC", r'a\b";c', "テスト"]}
    skkdict.write_skkdict(path, dictionary)
    assert skkdict.parse_skkdict(path, encoding="utf-8") == {"てすと": set(dictionary["てすと"])}
