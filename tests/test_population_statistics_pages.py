from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_population_statistics_pages():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("イギリスの人口統計", "いぎりすのじんこうとうけい") is not None
    assert validator.post_validate("人口統計", "じんこうとうけい") is None
