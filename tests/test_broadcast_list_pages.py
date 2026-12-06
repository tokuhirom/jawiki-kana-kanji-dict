from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_broadcast_list_pages():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("ごぶごぶの放送リスト", "ごぶごぶのほうそうりすと") is not None
    assert validator.post_validate("放送局", "ほうそうきょく") is None
