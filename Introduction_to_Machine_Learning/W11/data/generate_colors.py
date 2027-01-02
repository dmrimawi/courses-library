"""Generate the original synthetic color-image dataset (no downloads)."""
from pathlib import Path
import numpy as np
from matplotlib.colors import hsv_to_rgb


def generate(seed=2027):
    rng = np.random.default_rng(seed)
    labels = np.repeat(np.arange(3), 200)
    images = []
    yy, xx = np.mgrid[-1:1:32j, -1:1:32j]
    for k in labels:
        h = (k / 3 + rng.uniform(-.07, .07)) % 1
        s = rng.uniform(.40, 1)
        v = rng.uniform(.25, .95)
        lighting = (1 + rng.uniform(-.4, .4)*xx + rng.uniform(-.3, .3)*yy
                    + .10*np.sin(rng.uniform(2, 10)*xx + rng.uniform(2, 10)*yy))
        hsv = np.stack([(h+rng.normal(0,.018,xx.shape))%1,
                        np.clip(s+rng.normal(0,.045,xx.shape),0,1),
                        np.clip(v*lighting+rng.normal(0,.035,xx.shape),0,1)], -1)
        rgb = hsv_to_rgb(hsv)
        cut = int(32*rng.uniform(.55,.95))
        bg = hsv_to_rgb([rng.random(),rng.uniform(0,.65),rng.uniform(.25,.9)])
        rgb[:,cut:] = np.clip(bg+rng.normal(0,.06,(32,32-cut,3)),0,1)
        if rng.random()<.5: rgb = rgb.transpose(1,0,2)
        if rng.random()<.5: rgb = rgb[::-1]
        images.append(np.round(rgb*255).astype('uint8'))
    return np.array(images), labels


if __name__ == '__main__':
    images, labels = generate()
    root = Path(__file__).resolve().parent
    np.savez_compressed(root/'color_images.npz', images=images)
    np.save(root/'color_reference_labels.npy', labels)
    print(images.shape, np.bincount(labels))
