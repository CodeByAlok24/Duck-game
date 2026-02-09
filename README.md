# 🦆 Duck Hunt — Bird Shooting Game

A retro-style **Duck Hunt** clone built from scratch with **Python** and **Pygame**. Aim your rifle, shoot the ducks, and hit 10 to win — but watch out, if a duck gets too close to the hunter, it's game over!

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.5.2-green?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

---

## 📸 Screenshots

### 🎯 Gameplay — Hunt the Ducks!

<img width="985" height="736" alt="Screenshot 2026-02-10 021856" src="https://github.com/user-attachments/assets/3f8dd826-d89a-4bdf-b3ae-8df04bbcefc8" />


### 🏆 Victory — All 10 Ducks Down!

<img width="985" height="728" alt="Screenshot 2026-02-10 022122" src="https://github.com/user-attachments/assets/c336c804-d3c4-4667-903d-236d0eb66ed2" />


### 💀 Game Over — The Duck Got You!

<img width="986" height="730" alt="Screenshot 2026-02-10 022138" src="https://github.com/user-attachments/assets/f3f9c360-56c6-4318-afd7-e5879997fe0d" />


---

## 🎮 Gameplay Preview

| Feature         | Description                                                   |
| --------------- | ------------------------------------------------------------- |
| 🌄 **Scene**    | Colorful sky, grass field, animated flowers                   |
| 🦆 **Ducks**    | Animated mallard ducks with flapping wings                    |
| 🧑‍🌾 **Hunter**   | A detailed character that follows your mouse and aims a rifle |
| 🔫 **Shooting** | Click to fire — bullets fly toward your crosshair             |
| 🏆 **Win**      | Hit 10 ducks to trigger the Victory screen                    |
| 💀 **Lose**     | A duck touches the hunter → Game Over                         |

---

## ✨ Features

- **Classic Duck Hunt vibes** — retro-inspired shooting gameplay
- **Animated mallard ducks** with flapping wings, green heads, and orange beaks
- **Detailed hunter character** with a hunting rifle that rotates to aim at your cursor
- **Beautiful hand-drawn scene** — sky, grass, colorful flower clusters
- **HUD dashboard** — round counter, shot indicators, hit progress bar, and score
- **Win/Lose conditions** — hit 10 ducks to win, or get touched by a duck and lose
- **Auto-restart & manual restart** — game resets after 3 seconds, or press `R` / click the Restart button
- **Smooth 60 FPS** gameplay

---

## 🏗️ How I Built This

### Tech Stack

| Technology       | Purpose                                                    |
| ---------------- | ---------------------------------------------------------- |
| **Python 3**     | Core programming language                                  |
| **Pygame 2.5.2** | 2D game framework (rendering, input, audio loop)           |
| **math** module  | Trigonometry for gun aiming, wing animation, flower petals |

### Architecture — Single-File Game (`main.py`)

The entire game lives in one file for simplicity. Here's how it's structured:

```
main.py
├── Constants & Colors       — Screen size, Duck Hunt color palette
├── class Bird               — Duck entity (movement, bounce, animated draw)
├── class Hunter             — Player character (follows mouse, aims rifle)
├── class Bullet             — Projectile (directional velocity toward click)
├── class RestartButton      — UI restart button with hover state
├── Game Variables           — Score, round, shots, hits, timers
└── Main Game Loop
    ├── Background rendering — Sky, grass, flowers
    ├── HUD rendering        — Score bar, shot indicators, progress bar
    ├── Entity updates       — Bird movement, hunter aim, bullet travel
    ├── Collision detection  — Bullet↔Duck and Duck↔Hunter
    ├── Win/Lose screens     — Overlay with stats & countdown
    └── Event handling       — Mouse clicks, keyboard, quit
```

### Key Design Decisions

1. **No external assets** — Every visual (ducks, hunter, flowers, UI) is drawn with Pygame primitives (`draw.circle`, `draw.polygon`, `draw.ellipse`). This means **zero image files** and easy portability.

2. **Trigonometry-driven aiming** — The hunter's rifle angle is calculated with `math.atan2()` based on mouse position, giving a smooth, responsive aim feel.

3. **Animated wing flapping** — Each duck has a `wing_phase` offset and uses `math.sin()` over time to create natural-looking wing flaps at different rhythms.

4. **Bounce physics** — Ducks reverse direction when hitting screen edges, keeping them in the playable area.

5. **Shot economy** — You get 3 shots per round, then a 2-second reload. This forces careful aim rather than spray-and-click.

---

## 📂 Project Structure

```
Bird_game/
├── main.py              # Complete game source code (single file)
├── requirements.txt     # Python dependencies (pygame==2.5.2)
└── README.md            # You are here!
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.7+** installed — [Download Python](https://www.python.org/downloads/)
- **pip** (comes with Python)

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/<your-username>/Bird_game.git
cd Bird_game
```

**2. (Optional) Create a virtual environment**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the game**

```bash
python main.py
```

The game window (800 × 600) will open and you can start playing immediately!

---

## 🕹️ Controls

| Input              | Action                                        |
| ------------------ | --------------------------------------------- |
| **Mouse Move**     | Aim the crosshair & hunter's rifle            |
| **Left Click**     | Shoot a bullet toward the crosshair           |
| **R**              | Restart the game                              |
| **Restart Button** | Click the green button (top-right) to restart |
| **ESC**            | Quit the game                                 |

---

## 📖 Game Rules

1. **Ducks** spawn one at a time and fly around the screen bouncing off edges.
2. You have **3 shots per round**. After all 3 shots, the gun auto-reloads in 2 seconds.
3. Each duck hit scores **500 points**.
4. Hit **10 ducks** total → 🏆 **Victory!**
5. If a duck gets too close to the hunter → 💀 **Game Over!**
6. After a win or loss, the game **auto-restarts in 3 seconds** (or press `R`).

---

## 🧩 Game Classes Explained

### `Bird` 🦆

- Spawns at a random position in the sky area
- Moves with random horizontal & vertical speed
- Bounces off screen edges
- Drawn as a detailed mallard duck: brown body, green head, orange beak, animated wings

### `Hunter` 🧑‍🌾

- Positioned on the grass area
- Slowly follows the mouse cursor horizontally (with a dead zone to avoid jitter)
- Draws a full character: legs, torso, arms, head with hat, and a **rotating hunting rifle**

### `Bullet` 🔴

- Spawns from the hunter's position
- Travels in a straight line toward where you clicked
- Removed when it goes off-screen

### `RestartButton` 🔄

- Green button in the top-right corner
- Hover effect for visual feedback
- Resets all game state on click

---

## 🛠️ Customization Ideas

Want to make it your own? Here are some easy tweaks:

| What to change    | Where in `main.py`                       | Default      |
| ----------------- | ---------------------------------------- | ------------ |
| Screen size       | `SCREEN_WIDTH`, `SCREEN_HEIGHT`          | 800 × 600    |
| Duck speed        | `Bird.__init__()` → `speed_x`, `speed_y` | 2–4, 0.5–1.5 |
| Shots per round   | `MAX_SHOTS`                              | 3            |
| Ducks to win      | `MAX_HITS`                               | 10           |
| Points per hit    | Collision section → `score += 500`       | 500          |
| Duck spawn delay  | `BIRD_SPAWN_DELAY`                       | 3000 ms      |
| Hunter move speed | `Hunter.__init__()` → `self.speed`       | 3            |

---

## 🐛 Troubleshooting

| Problem                                         | Solution                                                      |
| ----------------------------------------------- | ------------------------------------------------------------- |
| `ModuleNotFoundError: No module named 'pygame'` | Run `pip install pygame`                                      |
| Game window doesn't open                        | Make sure you're using Python 3.7+ (`python --version`)       |
| Low FPS / laggy                                 | Close other heavy applications; the game targets 60 FPS       |
| Mouse feels unresponsive                        | The hunter has a 100px dead zone by design — aim further away |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## ⭐ Show Your Support

If you enjoyed this game, give it a ⭐ on GitHub — it helps others discover it!

---

> Built with ❤️ using Python & Pygame
