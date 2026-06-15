"""
Perlin Noise Terrain Generator
================================
Procedural 2D terrain map generation using Perlin Noise algorithm.
Generates a top-down biome map with water, sand, grass, forest, mountains and snow.

Usage:
    python perlin_noise.py
    python perlin_noise.py --seed 42 --width 400 --height 400 --scale 0.15 --output map.png
"""

import argparse
import numpy as np
import matplotlib.pyplot as plt


# ─── Math utilities ───────────────────────────────────────────────────────────

def dot_product(vector_a, vector_b):
    return vector_a[0] * vector_b[0] + vector_a[1] * vector_b[1]


def lerp(a, b, t):
    return a + t * (b - a)


def ease(x):
    """Smoothstep / Ken Perlin's fade function: 6t⁵ - 15t⁴ + 10t³"""
    return 6 * x**5 - 15 * x**4 + 10 * x**3


# ─── Perlin Noise ─────────────────────────────────────────────────────────────

class PerlinNoise:
    GRADIENTS = [[1, 1], [1, -1], [-1, 1], [-1, -1]]
    GRID_SIZE = 256

    def __init__(self, seed=0):
        np.random.seed(seed)
        self.grid = np.array(
            [self.GRADIENTS[np.random.randint(0, 4)]
             for _ in range(self.GRID_SIZE ** 2)]
        )

    def _gradient(self, ix, iy):
        return self.grid[(iy % self.GRID_SIZE) + (ix % self.GRID_SIZE) * self.GRID_SIZE]

    def get_noise(self, x, y):
        ix, iy = int(x), int(y)
        fx, fy = x - ix, y - iy

        u, v = ease(fx), ease(fy)

        corners = [
            (self._gradient(ix,     iy),     [fx,     fy    ]),
            (self._gradient(ix + 1, iy),     [fx - 1, fy    ]),
            (self._gradient(ix,     iy + 1), [fx,     fy - 1]),
            (self._gradient(ix + 1, iy + 1), [fx - 1, fy - 1]),
        ]

        inf_bl = dot_product(*corners[0])
        inf_br = dot_product(*corners[1])
        inf_tl = dot_product(*corners[2])
        inf_tr = dot_product(*corners[3])

        top    = lerp(inf_tl, inf_tr, u)
        bottom = lerp(inf_bl, inf_br, u)

        return (lerp(bottom, top, v) + 1) / 2


# ─── Biome mapping ────────────────────────────────────────────────────────────

BIOMES = [
    (0.30, [0.00, 0.30, 0.80]),   # deep water
    (0.40, [1.00, 1.00, 0.00]),   # sand / beach
    (0.57, [0.10, 0.80, 0.10]),   # grass
    (0.70, [0.00, 0.55, 0.00]),   # forest
    (0.87, [0.55, 0.27, 0.07]),   # mountains
    (1.00, [1.00, 1.00, 1.00]),   # snow
]


# ─── Map generation ───────────────────────────────────────────────────────────

def generate_noise_map(noise, width, height, scale):
    noise_map = np.empty((height, width))
    for y in range(height):
        for x in range(width):
            noise_map[y, x] = noise.get_noise(
                (x / width)  / scale,
                (y / height) / scale,
            )
    return noise_map


def noise_to_color_map(noise_map):
    h, w = noise_map.shape
    color_map = np.zeros((h, w, 3))
    for y in range(h):
        for x in range(w):
            v = noise_map[y, x]
            for threshold, color in BIOMES:
                if v < threshold:
                    color_map[y, x] = color
                    break
    return color_map


# ─── CLI ──────────────────────────────────────────────────────────────────────

def parse_args():
    parser = argparse.ArgumentParser(description="Perlin Noise Terrain Generator")
    parser.add_argument("--seed",   type=int,   default=56,          help="Random seed")
    parser.add_argument("--width",  type=int,   default=400,         help="Image width in pixels")
    parser.add_argument("--height", type=int,   default=400,         help="Image height in pixels")
    parser.add_argument("--scale",  type=float, default=0.2,         help="Noise scale (zoom level)")
    parser.add_argument("--output", type=str,   default="terrain.png", help="Output PNG filename")
    return parser.parse_args()


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    args = parse_args()

    print(f"Generating terrain — seed={args.seed}, size={args.width}×{args.height}, scale={args.scale}")

    noise     = PerlinNoise(seed=args.seed)
    noise_map = generate_noise_map(noise, args.width, args.height, args.scale)
    color_map = noise_to_color_map(noise_map)

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.imshow(color_map, interpolation="none", origin="lower")
    ax.set_title(f"Perlin Noise Terrain  (seed={args.seed})", fontsize=14)
    ax.axis("off")

    plt.tight_layout()
    plt.savefig(args.output, dpi=150, bbox_inches="tight")
    print(f"Saved → {args.output}")
    plt.show()


if __name__ == "__main__":
    main()
