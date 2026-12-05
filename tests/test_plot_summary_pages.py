from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_plot_summary_pages():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("千夜一夜物語のあらすじ", "せんやいちやものがたりのあらすじ") is not None
    assert validator.post_validate("封神演義の各回概要", "ほうしんえんぎのかくかいがいよう") is not None
    assert validator.post_validate("封神演義", "ほうしんえんぎ") is None
