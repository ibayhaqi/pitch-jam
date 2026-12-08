import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import main


class TestPitch(unittest.TestCase):
    def test_four_labeled_lines(self):
        self.assertEqual(len(main.LINES), 4)
        for line, label in zip(
            main.LINES, ["Name:", "Hook:", "Core loop:", "Why replay:"]
        ):
            self.assertTrue(line.startswith(label))

    def test_within_limits(self):
        text = "\n".join(main.LINES)
        self.assertLessEqual(len(text), 800)
        self.assertLessEqual(len(text.split()), 120)

    def test_slogan_present(self):
        self.assertIn(
            "a little more different beats a little better", main.LINES[3]
        )

    def test_deterministic_output_mode_644(self):
        outputs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
                subprocess.run(
                    [sys.executable, "-P", "-s", "main.py"],
                    check=True,
                    env=env,
                    cwd=os.path.join(os.path.dirname(__file__), ".."),
                )
                path = os.path.join(tmp, "entry.txt")
                self.assertEqual(oct(os.stat(path).st_mode)[-3:], "644")
                outputs.append(open(path, "rb").read())
        self.assertEqual(outputs[0], outputs[1])


class TestConsistencyGuards(unittest.TestCase):
    """Each guard must reject a pitch whose key phrase was removed."""

    def broken(self, index, old, new):
        lines = list(main.LINES)
        self.assertIn(old, lines[index])
        lines[index] = lines[index].replace(old, new)
        return lines

    def test_valid_pitch_passes(self):
        main.validate(list(main.LINES))  # must not raise

    def test_gravity_mutation_required(self):
        with self.assertRaises(ValueError):
            main.validate(self.broken(2, "tilts gravity", "shifts things"))

    def test_floor_mutation_required(self):
        with self.assertRaises(ValueError):
            main.validate(self.broken(2, "only while you move", "sometimes"))

    def test_shadow_mutation_required(self):
        with self.assertRaises(ValueError):
            main.validate(self.broken(2, "shadow", "echo"))

    def test_spill_fail_state_required(self):
        with self.assertRaises(ValueError):
            main.validate(self.broken(2, "spill and you restart", "be careful"))

    def test_glass_stake_continuity_required(self):
        with self.assertRaises(ValueError):
            main.validate(self.broken(2, "bump the glass", "bump the cup"))

    def test_compounding_mechanism_required(self):
        with self.assertRaises(ValueError):
            main.validate(self.broken(3, "compound", "appear"))

    def test_slogan_required_by_validator(self):
        with self.assertRaises(ValueError):
            main.validate(
                self.broken(
                    3,
                    "a little more different beats a little better",
                    "practice makes perfect",
                )
            )

    def test_embedded_newline_rejected(self):
        lines = list(main.LINES)
        lines[1] = lines[1].replace("platformer where", "platformer\nwhere")
        with self.assertRaises(ValueError):
            main.validate(lines)


if __name__ == "__main__":
    unittest.main()
