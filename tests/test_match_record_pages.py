from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_match_record_pages():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("羽生善治の戦績", "はぶよしはるのせんせき") is not None
    assert validator.post_validate("戦績", "せんせき") is None
