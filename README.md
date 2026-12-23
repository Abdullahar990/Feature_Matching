# Feature matching with ORB

Finds ORB features in an image and in a copy rotated by 90 degrees, and matches them by brute-force Hamming distance.

**More:** https://m-abdullah-ab.vercel.app/notebooks

![Saved output of the notebook](output.png)

## Run it

```sh
pip install -r requirements.txt jupyter
jupyter notebook Feature_Matching.ipynb
```

Tests: `pip install pytest ipykernel nbclient`, then `pytest`. They run the notebook's code cells and check the results.

## Input image

`cat.jpeg` is `skimage.data.chelsea()` from [scikit-image](https://scikit-image.org/), a photo of a cat by Stefan van der Walt, released as CC0. It replaces the original input, which was not in the repo.

## Limits

- The second image is an exact 90-degree rotation of the first, which is an easy case. It gives 496 keypoints in each and 496 matches.
- Tried on this one image only.
