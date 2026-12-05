from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_regional_industries():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("ミャンマーの農業", "みゃんまーののうぎょう") is not None
    assert validator.post_validate("農業", "のうぎょう") is None
