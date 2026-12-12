import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

EXPECTED = {
    "Dia1/dia1.py": "99912526\n544753692",
    "Dia2/dia2.py": "3865",
    "Dia2/dia2_part2.py": "6271",
    "Dia3/dia3.py": "343",
    "Dia3/dia3_part2.py": "1413",
    "Dia4/dia4.py": "8135",
    "Dia4/dia4_part2.py": "1782",
    "Dia5/dia5.py": "18957",
    "Dia5/dia5_part2.py": "40767683",
    "Dia6/dia6.py": "1461",
    "Dia6/dia6_part2.py": "34,39",
    "Dia7/dia7.py": "16465,19237",
    "Dia7/dia7_part2.py": "11489,10361",
    "Dia8/dia8.py": "rdmrwmhvrwbqhvrd",
    "Dia8/dia8_part2.py": "dmbqrvrdmbqhvwrd",
    "Dia9/dia9.py": "7949369805",
    "Dia9/dia9_part2.py": "8699156735",
    "Dia10/dia10.py": "52201304064",
    "Dia10/dia10_part2.py": "1094862744",
    "Dia11/dia11.py": "35083925",
    "Dia11/dia11_part2.py": "133742684096692",
    "Dia12/dia12.py": "990240950358056",
}


class SolutionSmokeTests(unittest.TestCase):
    def test_known_answers(self):
        for relative_path, expected in EXPECTED.items():
            with self.subTest(solution=relative_path):
                path = ROOT / "2026" / relative_path
                result = subprocess.run(
                    [sys.executable, path.name],
                    cwd=path.parent,
                    check=True,
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
                self.assertEqual(result.stdout.strip(), expected)


if __name__ == "__main__":
    unittest.main()
