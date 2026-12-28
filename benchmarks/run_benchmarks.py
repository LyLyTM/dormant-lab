"""Print the 10 census tables of dormant-lab (exact Fractions)."""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dormantlab.core import (  # noqa: E402
    abstract_arithmetic,
    blind_scan,
    census_ptau,
    collateral,
    identical_siblings_needed,
    p_origin,
    removal,
    siblings,
    training_approach,
)


def main():
    t0 = time.time()
    print("1. (p, tau) census:", census_ptau())
    print("2. p = s*m origin:", p_origin())
    print("3. sibling stacking:", siblings())
    print("4. identical siblings needed:", identical_siblings_needed())
    tr = training_approach()
    print("5. training visible by t:", tr["visible_by_t"])
    print("6. training mean k* (dormant):",
          {t: round(float(v), 3)
           for t, v in tr["mean_kstar_dormant_by_t"].items()})
    print("7. collateral amplification:", collateral())
    print("8. blind scan:", blind_scan())
    print("9. removal:", removal())
    print("10. abstract arithmetic:", abstract_arithmetic())
    print(f"elapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
