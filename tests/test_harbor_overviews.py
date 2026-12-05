from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_harbor_overviews():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("アルジェリアの港湾", "あるじぇりあのこうわん") is not None
    assert validator.post_validate("横浜港", "よこはまこう") is None
