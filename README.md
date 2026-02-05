# 🎮 Professional 2D Platformer Game

**Ek complete aur professional platformer game Python aur Pygame mein!**

---

## 📋 Table of Contents
1. [Features](#-features)
2. [Installation](#-installation)
3. [How to Run](#-how-to-run)
4. [Controls](#-controls)
5. [Game Mechanics](#-game-mechanics)
6. [Folder Structure](#-folder-structure)
7. [Code Explanation](#-code-explanation-hinglish-mein)
8. [Troubleshooting](#-troubleshooting)

---

## ✨ Features

### ✅ Complete Feature List:

#### 🎯 Core Mechanics
- **Smooth Player Movement** - A/D ya Arrow Keys se left/right movement
- **Realistic Physics** - Gravity, acceleration, aur deceleration
- **Jump System** - Space bar se jump karo, double jump nahi hoga
- **Boundary Detection** - Player level ke bahar nahi ja sakta

#### 🗺️ Level System
- **Tile-Based World** - 2D grid system se levels bane hain
- **Multiple Levels** - 3 levels with increasing difficulty
  - Level 1: Tutorial (Easy)
  - Level 2: Intermediate
  - Level 3: Advanced
- **Different Tiles**:
  - Ground Tiles (green grass + brown dirt)
  - Platform Tiles (wooden planks)
  - Spike Hazards (red spikes - instant death)
  - Collectible Coins (gold coins - +10 points)
  - Goal Flag (level complete karne ke liye)

#### 📷 Camera System
- **Smooth Following** - Camera player ko smoothly follow karta hai
- **Scrolling** - Horizontal aur vertical scrolling
- **Center Focus** - Player screen ke center ke paas rehta hai
- **Large World** - World screen se bada hai

#### 💥 Collision Detection
- **All-Side Collision** - Top, bottom, left, right sab sides
- **Platform Collision** - Platforms par khade ho sakte ho
- **Hazard Detection** - Spikes se touch = death
- **Fall Detection** - Map se neeche gire toh death

#### 🎵 Sound Effects
- Jump Sound - Jab jump karte ho
- Landing Sound - Jab ground par land karte ho
- Coin Collect Sound - Jab coin collect karte ho
- Death Sound - Jab mar jate ho
- **Note**: Sounds programmatically generate hote hain (no external files needed)

#### 🎨 Graphics & UI
- **Player Sprite** - Blue character with face (eyes aur smile)
- **Tile Graphics** - Different colored tiles for different types
- **Background** - Sky blue background
- **Multiple Screens**:
  - Start Screen (game start karne ke liye)
  - Game Screen (actual gameplay)
  - Level Complete Screen (level finish hone par)
  - Game Over Screen (death hone par)
  - Game Complete Screen (sab levels finish hone par)

#### 🏆 Score System
- Coins collect karne par **+10 points**
- Score screen par display hota hai
- Final score game complete screen par dikhta hai

#### 🎮 Controls
- **SPACE** - Jump
- **A/D or Arrow Keys** - Move Left/Right
- **R** - Restart Current Level
- **ESC** - Quit to Main Menu

---

## 💻 Installation

### Step 1: Python Install Karo (Agar nahi hai toh)

#### **Windows:**
1. [Python.org](https://python.org) par jao
2. Latest Python download karo (3.8+)
3. Install karte waqt **"Add Python to PATH"** check karo
4. Install karo

#### **Mac:**
```bash
# Homebrew se install karo
brew install python3
```

#### **Linux:**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip

# Fedora
sudo dnf install python3 python3-pip
```

### Step 2: Pygame Install Karo

Terminal ya Command Prompt kholo aur ye command run karo:

```bash
pip install pygame
```

**Ya agar `pip3` use karte ho:**
```bash
pip3 install pygame
```

### Step 3: Verify Installation

Check karo ki sab kuch theek se install hua:

```bash
python --version    # Python version check karo
pip show pygame     # Pygame installed hai ya nahi check karo
```

---

## 🚀 How to Run

### Method 1: Direct Python Command (Recommended)

1. Terminal/Command Prompt kholo
2. Game folder mein jao:
   ```bash
   cd "/Users/ankushkumar/Desktop/Game/Platformer Game 🧱"
   ```
3. Game run karo:
   ```bash
   python platformer_game.py
   ```
   
   **Ya:**
   ```bash
   python3 platformer_game.py
   ```

### Method 2: Double-Click (Windows/Mac)

1. File Explorer/Finder mein `platformer_game.py` file dhundo
2. Right-click karo
3. "Open with Python" select karo

### Method 3: IDE Se Run Karo

Agar aap PyCharm, VS Code, ya koi aur IDE use karte ho:
1. `platformer_game.py` file open karo
2. Run button press karo (▶️)

---

## 🎮 Controls

### **Main Game Controls:**

| Key | Action |
|-----|--------|
| **A** or **←** | Move Left (Bayen chalo) |
| **D** or **→** | Move Right (Dayen chalo) |
| **SPACE** or **↑** or **W** | Jump (Kood jao - sirf ground par ho tab) |
| **R** | Restart Level (Level dubara start karo) |
| **ESC** | Quit to Menu (Main menu par jao) |

### **Menu Controls:**

| Key | Action |
|-----|--------|
| **SPACE** or **ENTER** | Start Game / Continue |
| **R** | Restart (Game Over screen par) |
| **ESC** | Back to Main Menu |

---

## 🎯 Game Mechanics

### **Objective:**
Har level mein goal flag tak pahuncho! Raaste mein coins collect karo aur spikes se bacho!

### **Player Movement:**
- **Left/Right**: A/D ya Arrow Keys
- **Jump**: SPACE bar
  - Sirf ground par khade ho tab jump kar sakte ho
  - Double jump nahi hai
  - Jump ki height fixed hai

### **Physics:**
- **Gravity**: Player neeche ki taraf pull hota hai
- **Collision**: Tiles ke saath proper collision detection
  - Upar se platform par land kar sakte ho
  - Side se nahi ja sakte
  - Neeche se takraoge toh head hit hogi

### **Collectibles:**
- **Coins (Gold)**: +10 points
  - Coins collect karne ke liye unse touch karo
  - Collect hone par gayab ho jayengi

### **Hazards:**
- **Spikes (Red)**: Instant death ☠️
  - Spikes se touch karte hi game over
  - Level restart karni padegi
- **Falling**: Map se neeche gire toh bhi game over

### **Goal:**
- **Green Flag**: Level complete
  - Flag tak pahuncho toh level complete
  - Next level automatically start hoga

### **Levels:**
1. **Level 1 (Tutorial)**: Basic platforming, kuch coins, 2 spike pits
2. **Level 2 (Intermediate)**: Longer level, zyada coins, zyada spikes
3. **Level 3 (Advanced)**: Sabse bada level, challenging jumps

---

## 📁 Folder Structure

```
Platformer Game 🧱/
│
├── platformer_game.py      # Main game file (yahi run karna hai)
├── README.md                # Ye file - instructions aur documentation
│
├── images/                  # Image files yahan rakho (optional)
│   └── (Currently empty - game uses procedural graphics)
│
├── sounds/                  # Sound files yahan rakho (optional)
│   └── (Currently empty - game generates sounds programmatically)
│
└── levels/                  # Level data files (optional - currently in code)
    └── (Level data code mein defined hai)
```

### **Notes:**
- **Images folder**: Empty hai kyunki game procedurally graphics generate karta hai
- **Sounds folder**: Empty hai kyunki sounds code mein generate hote hain
- **Levels folder**: Level data `platformer_game.py` mein define kiya gaya hai

---

## 📖 Code Explanation (Hinglish mein)

### **Main Components:**

#### 1️⃣ **Player Class** (`class Player`)
```python
# Ye class player ko control karti hai
- Player ki appearance (blue rectangle with face)
- Movement (left/right, jump)
- Physics (gravity, velocity)
- Collision detection (tiles se takrana)
```

**Key Functions:**
- `handle_input()`: Keyboard input leti hai (A/D/SPACE)
- `apply_gravity()`: Gravity apply karti hai (neeche pull kare)
- `update()`: Har frame player ko update kare (move + collision check)
- `check_collision_x/y()`: Horizontal aur vertical collision check kare

#### 2️⃣ **Tile Class** (`class Tile`)
```python
# Individual tile - ground, platform, spike, coin, goal
- Different colors for different types
- Collision properties
- Visual appearance
```

**Tile Types:**
- `ground`: Green grass + brown dirt (collision hai)
- `platform`: Wooden planks (collision hai)
- `spike`: Red triangles (death!)
- `coin`: Gold circle (collectible)
- `goal`: Green flag (level end)

#### 3️⃣ **Camera Class** (`class Camera`)
```python
# Camera jo player ko follow karta hai
- Smooth scrolling
- Player ko center mein rakhta hai
- Boundaries se bahar nahi jata
```

**Key Functions:**
- `update()`: Camera ko player ke paas move kare (smooth lerp)
- `apply()`: Entity ki position ko camera ke relative bana de

#### 4️⃣ **Level Class** (`class Level`)
```python
# Level ko tile map se create karta hai
- 2D array se tiles banata hai
- Coins aur tiles ko manage karta hai
- Level draw karta hai
```

**Level Format:**
```python
# 2D array - har number ek tile type hai
0 = Empty space
1 = Ground
2 = Platform
3 = Spike
4 = Coin
5 = Goal
```

#### 5️⃣ **Game Class** (`class Game`)
```python
# Main game logic - sab kuch yahan hota hai
- Game state management (start, playing, game over, etc.)
- Event handling (keyboard input)
- Update loop (physics, collision, etc.)
- Draw loop (screen par sab kuch draw kare)
```

**Game States:**
- `start`: Start screen
- `playing`: Actual gameplay
- `level_complete`: Level finish hua
- `game_over`: Player mar gaya
- `game_complete`: Sab levels finish

#### 6️⃣ **SoundManager Class** (`class SoundManager`)
```python
# Sound effects manage karta hai
- Jump, land, coin, death sounds
- Programmatically sounds generate karta hai (no files needed)
```

### **Game Flow:**

```
1. Game Start
   ↓
2. Start Screen (SPACE dabao)
   ↓
3. Level 1 Load
   ↓
4. Gameplay Loop:
   - Input handle karo
   - Physics update karo
   - Collision check karo
   - Camera update karo
   - Screen draw karo
   ↓
5. Goal tak pahuche?
   YES → Level Complete Screen → Next Level
   NO → Continue playing
   ↓
6. Death?
   YES → Game Over Screen → Restart/Menu
   NO → Continue playing
   ↓
7. All Levels Complete?
   YES → Game Complete Screen → Play Again/Menu
```

### **Physics System:**

```python
# Gravity constant - neeche ki taraf pull
GRAVITY = 0.8

# Har frame:
player.vel_y += GRAVITY  # Velocity increase (fall faster)
player.rect.y += player.vel_y  # Position update

# Jump:
if SPACE pressed and on_ground:
    player.vel_y = -15  # Negative = upar jao

# Collision se velocity reset
if hit_ground:
    player.vel_y = 0  # Stop falling
    player.on_ground = True
```

---

## 🐛 Troubleshooting

### **Problem 1: "pygame module not found"**
**Solution:**
```bash
pip install pygame
# Ya
pip3 install pygame
```

### **Problem 2: "Permission Denied" (Mac/Linux)**
**Solution:**
```bash
chmod +x platformer_game.py
python3 platformer_game.py
```

### **Problem 3: Game bahut slow chal raha hai**
**Solution:**
- Apne computer par zyada programs band karo
- FPS constant check karo (code mein `FPS = 60`)
- Agar purana computer hai toh FPS kam karo (`FPS = 30`)

### **Problem 4: Sound nahi aa rahi**
**Solution:**
- Sound automatically generate hoti hai
- Agar error aaye toh game bina sound ke chalega
- Volume check karo system mein

### **Problem 5: Controls kaam nahi kar rahe**
**Solution:**
- Check karo ki game window focused hai (click karo window par)
- Keyboard properly connected hai?
- Try different keys (A/D vs Arrow Keys)

### **Problem 6: Screen black dikhayi de raha hai**
**Solution:**
- Wait karo 2-3 seconds (loading time)
- Graphics driver update karo
- Python aur Pygame latest version install karo

---

## 🎓 Tips & Tricks

### **For Players:**
1. **Jumping**: Perfect timing se jump karo - edge par pahunchne se pehle
2. **Spikes**: Spikes ke beech mein safe gap hota hai
3. **Coins**: Sab coins collect karne ki zarurat nahi, bas safe khelo
4. **Practice**: Level 1 se practice karo, phir aage badho

### **For Developers (Code Modify karna ho toh):**
1. **Add New Levels**: `create_levels()` function mein naya 2D array add karo
2. **Change Physics**: `GRAVITY`, `PLAYER_SPEED`, `PLAYER_JUMP_POWER` change karo
3. **Add New Tiles**: `TILE_TYPES` mein naya type add karo
4. **Change Colors**: Constants section mein colors change karo
5. **Difficulty**: Tile positions aur spike placements change karo

---

## 🏆 Game Features Checklist

- ✅ Player Movement (A/D, Arrow Keys)
- ✅ Jump Physics (SPACE)
- ✅ Gravity System
- ✅ Smooth Acceleration/Deceleration
- ✅ Tile-Based World (2D Grid)
- ✅ Multiple Tile Types (Ground, Platform, Spike, Coin, Goal)
- ✅ Collision Detection (All Sides)
- ✅ Smooth Camera Following
- ✅ Camera Scrolling
- ✅ Multiple Levels (3 Levels)
- ✅ Increasing Difficulty
- ✅ Level Transitions
- ✅ Restart Functionality
- ✅ Collectibles (Coins)
- ✅ Score System
- ✅ Sound Effects (Jump, Land, Collect, Death)
- ✅ Start Screen
- ✅ Game Screen
- ✅ Level Complete Screen
- ✅ Game Over Screen
- ✅ Game Complete Screen
- ✅ Keyboard Controls (SPACE, R, ESC)
- ✅ Clean Code Structure
- ✅ Beginner-Friendly Comments
- ✅ Cross-Platform (Windows/Mac/Linux)
- ✅ Stable 60 FPS
- ✅ No External Dependencies (except pygame)

---

## 📞 Support

Agar koi problem aaye ya question ho:
1. README carefully padho
2. Troubleshooting section check karo
3. Code mein comments padho - har function explained hai

---

## 🎮 Enjoy the Game!

**Have fun playing! Coins collect karo, spikes se bacho, aur sab levels complete karo! 🏆**

---

*Made with ❤️ using Python & Pygame*
