"""Language ID scoring in the open_li52 and open_li110 ASR recipes."""

import os
import subprocess
from pathlib import Path

import pytest

EGS2 = Path(__file__).resolve().parents[3] / "egs2"
pytestmark = pytest.mark.skipif(os.name == "nt", reason="Recipes use POSIX scripts")


@pytest.mark.parametrize("recipe", ["open_li52", "open_li110"])
def test_score_lang_id_runs_from_the_recipe(tmp_path, recipe):
    data = tmp_path / "dump" / "raw" / "test"
    decode = tmp_path / "exp" / "decode_asr" / "test"
    data.mkdir(parents=True)
    decode.mkdir(parents=True)
    (data / "text").write_text("utt1 [EN] hello\nutt2 [FR] bonjour\n")
    (data / "utt2spk").write_text("utt1 spk1\nutt2 spk2\n")
    (decode / "text").write_text("utt1 [EN] hello\nutt2 [DE] bonjour\n")

    subprocess.run(
        [
            "bash",
            "local/score.sh",
            "--dump_dir",
            str(tmp_path / "dump"),
            str(tmp_path / "exp"),
        ],
        cwd=EGS2 / recipe / "asr1",
        check=True,
    )

    result = (decode / "score_lang_id" / "result.txt").read_text()
    assert "Accuracy 0.5000 (1/2)" in result
