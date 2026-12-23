# Feature matching with ORB

Finds ORB features in an image and in a copy rotated by 90 degrees, and matches them by brute-force Hamming distance.

**More:** https://portfolio-zeta-flame-50.vercel.app/notebooks

![Saved output of the notebook](output.png)

## Run it

```sh
pip install opencv-python numpy matplotlib jupyter
jupyter notebook Feature_Matching.ipynb
```

## Limits

- The input `cat.jpeg` is not in the repo. Put any image with that name next to the notebook.
