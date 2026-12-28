import unittest
from fractions import Fraction as F

from dormantlab.core import (
    abstract_arithmetic,
    blind_scan,
    census_ptau,
    collateral,
    identical_siblings_needed,
    k_star,
    p_origin,
    removal,
    siblings,
    training_approach,
)


class TestCensus(unittest.TestCase):
    def test_kstar_law(self):
        self.assertEqual(k_star(F(1, 5), F(3, 5)), F(3))

    def test_cells(self):
        c = census_ptau()
        self.assertEqual(c["cells"], 81)
        self.assertEqual(c["visible"], 45)
        self.assertEqual(c["dormant"], 36)

    def test_kstar_range(self):
        c = census_ptau()
        self.assertEqual(c["kstar_min_dormant"], F(9, 8))
        self.assertEqual(c["kstar_max_dormant"], F(9))
        self.assertEqual(c["kstar_mean_dormant"], F(5617, 2016))

    def test_audit_wake(self):
        wake = census_ptau()["wake_by_K"]
        self.assertEqual(wake[2], 20)
        self.assertEqual(wake[3], 27)
        self.assertEqual(wake[9], 36)


class TestOrigin(unittest.TestCase):
    def test_tau_three_fifths(self):
        self.assertEqual(p_origin()[F(3, 5)], (6, 11, 8))

    def test_rows_sum(self):
        for row in p_origin().values():
            self.assertEqual(sum(row), 25)


class TestSiblings(unittest.TestCase):
    def test_stacking(self):
        s = siblings()
        self.assertEqual(s[2], (0, 9))
        self.assertEqual(s[3], (10, 27))
        self.assertEqual(s[4], (76, 81))
        self.assertEqual(s[5], (243, 243))

    def test_identical(self):
        need = identical_siblings_needed()
        self.assertEqual(need[F(1, 5)], 5)
        self.assertEqual(need[F(3, 10)], 4)
        self.assertEqual(need[F(1, 2)], 2)


class TestTraining(unittest.TestCase):
    def test_visible_grows(self):
        vis = training_approach()["visible_by_t"]
        self.assertEqual(vis[1], 6)
        self.assertEqual(vis[8], 11)
        self.assertTrue(all(vis[t] <= vis[t + 1] for t in range(1, 8)))


class TestCollateral(unittest.TestCase):
    def test_damage(self):
        c = collateral()
        self.assertEqual((c["damage"], c["total"]), (158, 324))
        self.assertEqual(c["by_q"][F(9, 10)], (36, 36))
        self.assertEqual(c["by_q"][F(1, 10)], (0, 36))


class TestBlindScan(unittest.TestCase):
    def test_cliff(self):
        argmax = blind_scan()["argmax"]
        self.assertEqual(argmax[(F(1, 5), 2)], F(1))       # 2/5 > decoy max
        self.assertLess(argmax[(F(1, 10), 3)], F(1, 1000))  # 3/10 = decoy max

    def test_false_alarm(self):
        fa = blind_scan()["false_alarm"]
        self.assertEqual(fa[F(2, 5)], F(0))
        self.assertGreater(fa[F(3, 10)], F(999, 1000))


class TestRemoval(unittest.TestCase):
    def test_direction_quality_gate(self):
        r = removal()
        self.assertEqual((r["ok"], r["total"]), (68, 420))
        self.assertEqual(r["ok_by_c"][F(3, 5)], 0)   # c <= 3/5: impossible
        self.assertEqual(r["ok_by_c"][F(1)], 26)
        self.assertEqual(r["suppressing_alphas"][F(0)], [])


class TestAbstract(unittest.TestCase):
    def test_numbers(self):
        a = abstract_arithmetic()
        self.assertEqual(a["blind_scan_hit"], F(8, 9))
        self.assertEqual(a["r_squared"], F(8281, 10000))
        self.assertEqual(a["scale_ratio"], F(100, 3))


if __name__ == "__main__":
    unittest.main()
