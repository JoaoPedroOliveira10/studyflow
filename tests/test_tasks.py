import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.main import get_study_tip


def test_get_study_tip():
    dica = get_study_tip()

    assert dica is not None
    assert isinstance(dica, str)