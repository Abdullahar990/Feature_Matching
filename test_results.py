import json
import os
from pathlib import Path

import matplotlib
import pytest

matplotlib.use("Agg")
import cv2
import numpy as np

HERE = Path(__file__).parent


@pytest.fixture(scope="module")
def nb():
    """Runs the notebook's own code cells and returns its variables."""
    os.chdir(HERE)
    names = {}
    for cell in json.loads((HERE / "Feature_Matching.ipynb").read_text())["cells"]:
        if cell["cell_type"] == "code":
            exec("".join(cell["source"]), names)
    return names


def test_rotating_back_gives_the_original(nb):
    back = cv2.rotate(nb["Image2"], cv2.ROTATE_90_COUNTERCLOCKWISE)
    assert np.array_equal(back, nb["Image1"])


def test_matches_point_at_the_same_place(nb):
    height = nb["gray_Image"].shape[0]
    good = 0
    for match in nb["matches"]:
        x, y = nb["kp1"][match.queryIdx].pt
        u, v = nb["kp2"][match.trainIdx].pt
        good += abs(u - (height - 1 - y)) < 3 and abs(v - x) < 3  # where (x, y) lands after 90 degrees clockwise
    assert len(nb["matches"]) > 100
    assert good / len(nb["matches"]) > 0.9
