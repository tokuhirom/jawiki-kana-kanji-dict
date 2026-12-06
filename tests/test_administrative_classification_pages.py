from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_administrative_classification_pages():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("台湾の行政区分", "たいわんのぎょうせいくぶん") is not None
    assert validator.post_validate("行政区分", "ぎょうせいくぶん") is None
