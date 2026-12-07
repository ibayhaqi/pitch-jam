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


if __name__ == "__main__":
    unittest.main()
