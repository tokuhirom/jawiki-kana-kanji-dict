from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_international_relations_overviews():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("イギリスの国際関係", "いぎりすのこくさいかんけい") is not None
    assert validator.post_validate("国際関係", "こくさいかんけい") is None
