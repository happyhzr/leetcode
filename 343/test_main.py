from main import Solution


def test_integerBreak():
    s = Solution()
    assert s.integerBreak(2) == 1
    assert s.integerBreak(10) == 36
