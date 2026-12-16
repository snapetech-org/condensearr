import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from condensearr import (
    RenderConfig,
    merge_segments,
    pad_segments,
    render_concat_segments,
)


class Replay(unittest.TestCase):
    def test_neutral_cut(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root)
            original = folder / "result-3-0.mp4"
            subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-f",
                    "lavfi",
                    "-i",
                    "testsrc2=size=96x64:duration=6",
                    "-metadata",
                    "title=winner 3-0",
                    str(original),
                ],
                check=True,
            )
            before = original.read_bytes()
            out = folder / "cut.mp4"
            segs = merge_segments(
                pad_segments([(1, 2), (2.4, 3), (5, 6)], 0.6, 0, 6), 0
            )
            self.assertEqual(len(segs), 2)
            render_concat_segments(
                original,
                segs,
                out,
                RenderConfig(container="mp4", neutral_replay=True, parallel_jobs=1),
                folder,
            )
            data = json.loads(out.with_suffix(".replay.json").read_text())
            self.assertEqual(data["segments"][1]["source"], 4.4)
            self.assertGreater(data["segments"][1]["at"], 2)
            self.assertEqual(data["cutBytes"], out.stat().st_size)
            self.assertNotIn("3-0", str(data))
            self.assertNotIn(
                b"winner",
                subprocess.check_output(
                    [
                        "ffprobe",
                        "-v",
                        "error",
                        "-show_streams",
                        "-show_format",
                        str(out),
                    ]
                ),
            )
            self.assertEqual(before, original.read_bytes())


if __name__ == "__main__":
    unittest.main()
