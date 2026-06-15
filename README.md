# 🗺️ Perlin Noise Terrain Generator

A procedural 2D terrain map generator implemented from scratch in Python, using the **Perlin Noise** algorithm. Generates top-down biome maps with smooth, natural-looking landscapes.

![Terrain example](terrain.png)

---

## ✨ Features

- **Pure Python implementation** of the Perlin Noise algorithm (no noise libraries)
- Configurable **seed, resolution, and zoom level** via CLI arguments
- Automatic **PNG export**
- 6 distinct **biomes**: deep water, beach, grassland, forest, mountains, snow

---

## 🚀 Quick Start

```bash
# Install dependencies
pip install numpy matplotlib

# Run with default settings
python perlin_noise.py

# Custom map
python perlin_noise.py --seed 123 --width 600 --height 600 --scale 0.15 --output my_map.png
```

### CLI Options

| Argument   | Default      | Description                        |
|------------|--------------|------------------------------------|
| `--seed`   | `56`         | Random seed (same seed = same map) |
| `--width`  | `400`        | Image width in pixels              |
| `--height` | `400`        | Image height in pixels             |
| `--scale`  | `0.2`        | Noise zoom level (lower = zoomed in) |
| `--output` | `terrain.png`| Output filename                    |

---

## 🧠 How It Works

Perlin Noise generates smooth, pseudo-random values by:

1. **Placing a gradient grid** — each vertex of a regular grid is assigned a random gradient vector
2. **Computing dot products** — for any point (x, y), the dot product between the gradient and the distance vector is computed for all 4 surrounding vertices
3. **Interpolating** — values are smoothly blended using a **fade function** (6t⁵ - 15t⁴ + 10t³) that avoids harsh transitions
4. **Mapping to biomes** — the resulting value (0–1) is mapped to a color according to altitude thresholds

```
Noise value   →   Biome
< 0.30        →   🌊 Deep Water
< 0.40        →   🏖️  Beach / Sand
< 0.57        →   🌿 Grassland
< 0.70        →   🌲 Forest
< 0.87        →   ⛰️  Mountains
≤ 1.00        →   ❄️  Snow
```

---

## 🗂️ Project Structure

```
perlin-noise-terrain/
│
├── perlin_noise.py   # Main script
├── terrain.png       # Sample output
└── README.md
```

---

## 🛠️ Built With

- **Python 3.x**
- [NumPy](https://numpy.org/) — array operations
- [Matplotlib](https://matplotlib.org/) — rendering & export

---

## 📚 References

- [Ken Perlin's original paper](https://mrl.cs.nyu.edu/~perlin/paper445.pdf)
- [Understanding Perlin Noise — Adrian's Soapbox](https://adrianb.io/2014/08/09/perlinnoise.html)
