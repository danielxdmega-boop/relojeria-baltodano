import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from precio import precio_detal, precio_mayoreo  # noqa: E402


def test_detal():
    # 10000 * 1.13 / 0.77 = 14675.32... -> 14676
    assert precio_detal(10000) == 14676


def test_mayoreo():
    # 10000 * 1.13 * 1.15 = 12995
    assert precio_mayoreo(10000) == 12995



if __name__ == "__main__":
    test_detal(); test_mayoreo()
    print("ok")
