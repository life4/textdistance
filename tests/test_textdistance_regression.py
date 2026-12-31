import pytest
from textdistance.algorithms.token_based import Tversky


def test_missing_weight_does_not_imply_perfect_similarity():
    with pytest.raises(ValueError, match="weight"):
        Tversky(ks=[1], external=False)("a", "ab")
    assert Tversky(ks=[1, 1], external=False)("a", "ab") == 0.5
    assert Tversky(external=False)("a", "ab") == 0.5
