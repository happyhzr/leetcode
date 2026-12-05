from main import Solution


def test_numTrees():
    s = Solution()
    assert s.numTrees(3) == 5
    assert s.numTrees(1) == 1
