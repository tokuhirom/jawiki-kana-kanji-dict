from runpy import run_path

import pytest


preproc = run_path("bin/makedict.py")["preproc"]


@pytest.mark.parametrize(
    "yomi,kanji",
    [
        ("しんじゅくくのちょうめい", "新宿区の町名"),
        ("いけだしのちめい", "池田市の地名"),
        ("さっぽろしないのとおり", "札幌市内の通り"),
        ("あらしのでぃすこぐらふぃ", "嵐のディスコグラフィ"),
        ("びーとるずのさくひん", "ビートルズの作品"),
        ("あつりょくのひかく", "圧力の比較"),
    ],
)
def test_excludes_meta_page_lists(yomi, kanji):
    assert preproc({yomi: [kanji]}, {})[yomi] == []


@pytest.mark.parametrize(
    "yomi,kanji",
    [
        ("しんじゅくく", "新宿区"),
        ("あおやまどおり", "青山通り"),
        ("でぃすこぐらふぃ", "ディスコグラフィ"),
        ("さくひん", "作品"),
        ("ひかくぶんがく", "比較文学"),
        ("にちおうぶんかひかく", "日欧文化比較"),
    ],
)
def test_keeps_words_and_names(yomi, kanji):
    assert preproc({yomi: [kanji]}, {})[yomi] == [kanji]
