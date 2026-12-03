from runpy import run_path


preproc = run_path("bin/makedict.py")["preproc"]


def test_administrative_division_meta_pages():
    entries = {
        "めきしこのぎょうせいくかく": ["メキシコの行政区画"],
        "ふらんすのちほうぎょうせいくかく": ["フランスの地方行政区画"],
        "めきしこ": ["メキシコ"],
        "ぎょうせいくかく": ["行政区画"],
    }
    result = preproc(entries, {})
    assert result["めきしこのぎょうせいくかく"] == []
    assert result["ふらんすのちほうぎょうせいくかく"] == []
    assert result["めきしこ"] == ["メキシコ"]
    assert result["ぎょうせいくかく"] == ["行政区画"]
