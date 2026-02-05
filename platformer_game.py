"""
🎮 PROFESSIONAL 2D PLATFORMER GAME 🎮
Built with Python & Pygame

Author: Antigravity AI
Features: Smooth camera, tile system, multiple levels, collectibles, sounds
"""

import pygame
import sys
import os
import json
from pygame import mixer

# Initialize Pygame
pygame.init()
mixer.init()

# ========================
# GAME CONSTANTS (Ye game ki basic settings hain)
# ========================

# Screen Settings
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
FPS = 60

# Colors (RGB format mein colors)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SKY_BLUE = (135, 206, 235)
GRASS_GREEN = (34, 139, 34)
DARK_GREEN = (0, 100, 0)
BROWN = (139, 69, 19)
GOLD = (255, 215, 0)
RED = (220, 20, 60)
BLUE = (30, 144, 255)
GRAY = (128, 128, 128)

# Tile Settings (Har tile 50x50 pixels ki hai)
TILE_SIZE = 50
TILE_TYPES = {
    0: None,           # Empty space
    1: 'ground',       # Ground tile (collision hai)
    2: 'platform',     # Platform tile (collision hai)
    3: 'spike',        # Spike hazard (death)
    4: 'coin',         # Collectible coin
    5: 'goal'          # Level end goal
}

# Physics Constants (Player ki movement ke liye)
GRAVITY = 0.8
PLAYER_SPEED = 5
PLAYER_JUMP_POWER = -15
PLAYER_MAX_FALL_SPEED = 15

# Camera Settings (Camera kitna smooth follow kare)
CAMERA_SPEED = 0.1
CAMERA_OFFSET_X = SCREEN_WIDTH // 2
CAMERA_OFFSET_Y = SCREEN_HEIGHT // 2

# ========================
# CAMERA CLASS (Ye player ko follow karta hai)
# ========================

class Camera:
    """
    Camera class jo player ko smoothly follow karta hai
    """
    def __init__(self, width, height):
        self.camera = pygame.Rect(0, 0, width, height)
        self.width = width
        self.height = height
        
    def apply(self, entity):
        """Entity ki position ko camera ke relative banata hai"""
        return entity.rect.move(-self.camera.x, -self.camera.y)
    
    def apply_rect(self, rect):
        """Rectangle ko camera ke relative banata hai"""
        return rect.move(-self.camera.x, -self.camera.y)
    
    def update(self, target):
        """Camera ko target (player) ke paas smoothly move karta hai"""
        # Target position calculate karo
        x = target.rect.centerx - CAMERA_OFFSET_X
        y = target.rect.centery - CAMERA_OFFSET_Y
        
        # Smoothly move karo (lerp technique)
        self.camera.x += (x - self.camera.x) * CAMERA_SPEED
        self.camera.y += (y - self.camera.y) * CAMERA_SPEED
        
        # Camera ko boundaries mein rakho
        self.camera.x = max(0, min(self.camera.x, self.width - SCREEN_WIDTH))
        self.camera.y = max(0, min(self.camera.y, self.height - SCREEN_HEIGHT))

# ========================
# TILE CLASS (Har tile ke liye)
# ========================

class Tile(pygame.sprite.Sprite):
    """
    Individual tile class - ground, platform, spike, etc.
    """
    def __init__(self, x, y, tile_type):
        super().__init__()
        self.tile_type = tile_type
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        
        # Tile type ke according color set karo
        if tile_type == 'ground':
            # Grass green upar, brown neeche
            self.image.fill(BROWN)
            pygame.draw.rect(self.image, GRASS_GREEN, (0, 0, TILE_SIZE, TILE_SIZE // 3))
            # Border add karo
            pygame.draw.rect(self.image, DARK_GREEN, (0, 0, TILE_SIZE, TILE_SIZE), 2)
            
        elif tile_type == 'platform':
            # Brown wooden platform
            self.image.fill(BROWN)
            # Wood lines draw karo
            for i in range(0, TILE_SIZE, 10):
                pygame.draw.line(self.image, (100, 50, 10), (i, 0), (i, TILE_SIZE), 1)
            pygame.draw.rect(self.image, (80, 40, 5), (0, 0, TILE_SIZE, TILE_SIZE), 3)
            
        elif tile_type == 'spike':
            # Red spikes
            self.image.fill(BLACK)
            # Triangle spikes draw karo
            points = [
                (TILE_SIZE // 4, TILE_SIZE),
                (TILE_SIZE // 2, 0),
                (3 * TILE_SIZE // 4, TILE_SIZE)
            ]
            pygame.draw.polygon(self.image, RED, points)
            
        elif tile_type == 'coin':
            # Gold coin
            self.image.fill((0, 0, 0, 0))  # Transparent
            pygame.draw.circle(self.image, GOLD, (TILE_SIZE // 2, TILE_SIZE // 2), TILE_SIZE // 3)
            pygame.draw.circle(self.image, (255, 255, 0), (TILE_SIZE // 2, TILE_SIZE // 2), TILE_SIZE // 3, 3)
            
        elif tile_type == 'goal':
            # Green flag/goal
            self.image.fill((0, 0, 0, 0))  # Transparent
            pygame.draw.rect(self.image, (0, 200, 0), (10, 5, 30, 20))
            pygame.draw.rect(self.image, (50, 50, 50), (5, 0, 5, TILE_SIZE))
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

# ========================
# PLAYER CLASS (Ye game ka hero hai)
# ========================

class Player(pygame.sprite.Sprite):
    """
    Player class with movement, jumping, and collision detection
    """
    def __init__(self, x, y):
        super().__init__()
        # Player appearance (Blue rectangle for now)
        self.width = 40
        self.height = 50
        self.image = pygame.Surface((self.width, self.height))
        self.image.fill(BLUE)
        
        # Add face to player
        pygame.draw.circle(self.image, WHITE, (10, 15), 5)  # Left eye
        pygame.draw.circle(self.image, WHITE, (30, 15), 5)  # Right eye
        pygame.draw.circle(self.image, BLACK, (10, 15), 2)  # Left pupil
        pygame.draw.circle(self.image, BLACK, (30, 15), 2)  # Right pupil
        pygame.draw.arc(self.image, WHITE, (10, 25, 20, 15), 3.14, 6.28, 2)  # Smile
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Physics variables
        self.vel_x = 0  # Horizontal velocity
        self.vel_y = 0  # Vertical velocity
        self.on_ground = False
        self.facing_right = True
        
        # Animation variables
        self.jump_animation = 0
        
    def handle_input(self):
        """Keyboard input handle karta hai"""
        keys = pygame.key.get_pressed()
        
        # Left/Right movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -PLAYER_SPEED
            self.facing_right = False
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = PLAYER_SPEED
            self.facing_right = True
        else:
            self.vel_x = 0
        
        # Jump (sirf ground par ho tab)
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.vel_y = PLAYER_JUMP_POWER
            self.on_ground = False
            return 'jump'  # Sound effect ke liye
        
        return None
    
    def apply_gravity(self):
        """Gravity apply karta hai"""
        self.vel_y += GRAVITY
        
        # Maximum fall speed limit
        if self.vel_y > PLAYER_MAX_FALL_SPEED:
            self.vel_y = PLAYER_MAX_FALL_SPEED
    
    def update(self, tiles):
        """Player ko update karta hai - movement aur collision"""
        # Gravity apply karo
        self.apply_gravity()
        
        # Horizontal movement
        self.rect.x += self.vel_x
        self.check_collision_x(tiles)
        
        # Vertical movement
        self.rect.y += self.vel_y
        self.on_ground = False  # Reset, collision check karega
        collision_result = self.check_collision_y(tiles)
        
        # Simple jump animation
        if not self.on_ground:
            self.jump_animation = min(self.jump_animation + 0.2, 1)
        else:
            self.jump_animation = max(self.jump_animation - 0.2, 0)
        
        return collision_result
    
    def check_collision_x(self, tiles):
        """Horizontal collision check karta hai"""
        for tile in tiles:
            if tile.tile_type in ['ground', 'platform']:
                if self.rect.colliderect(tile.rect):
                    # Right jaa rahe ho
                    if self.vel_x > 0:
                        self.rect.right = tile.rect.left
                    # Left jaa rahe ho
                    elif self.vel_x < 0:
                        self.rect.left = tile.rect.right
    
    def check_collision_y(self, tiles):
        """Vertical collision check karta hai aur hazards detect karta hai"""
        for tile in tiles:
            if tile.tile_type in ['ground', 'platform']:
                if self.rect.colliderect(tile.rect):
                    # Neeche gir rahe ho
                    if self.vel_y > 0:
                        self.rect.bottom = tile.rect.top
                        self.vel_y = 0
                        self.on_ground = True
                        return 'land'  # Landing sound ke liye
                    # Upar jaa rahe ho
                    elif self.vel_y < 0:
                        self.rect.top = tile.rect.bottom
                        self.vel_y = 0
            
            # Spike collision (death)
            elif tile.tile_type == 'spike':
                if self.rect.colliderect(tile.rect):
                    return 'death'
            
            # Goal collision (level complete)
            elif tile.tile_type == 'goal':
                if self.rect.colliderect(tile.rect):
                    return 'goal'
        
        return None
    
    def collect_coin(self, coins):
        """Coins collect karta hai"""
        collected = []
        for coin in coins:
            if self.rect.colliderect(coin.rect):
                collected.append(coin)
        return collected

# ========================
# LEVEL CLASS (Har level ki tile arrangement)
# ========================

class Level:
    """
    Level class jo tile map se level banata hai
    """
    def __init__(self, level_data):
        self.tiles = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.width = 0
        self.height = 0
        self.spawn_x = 100
        self.spawn_y = 100
        
        self.load_level(level_data)
    
    def load_level(self, level_data):
        """Level data se tiles create karta hai"""
        self.height = len(level_data) * TILE_SIZE
        self.width = len(level_data[0]) * TILE_SIZE if level_data else 0
        
        for row_index, row in enumerate(level_data):
            for col_index, tile_id in enumerate(row):
                if tile_id != 0:
                    x = col_index * TILE_SIZE
                    y = row_index * TILE_SIZE
                    
                    tile_type = TILE_TYPES[tile_id]
                    tile = Tile(x, y, tile_type)
                    
                    if tile_type == 'coin':
                        self.coins.add(tile)
                    else:
                        self.tiles.add(tile)
    
    def draw(self, screen, camera):
        """Level ko screen par draw karta hai"""
        # Draw tiles
        for tile in self.tiles:
            screen.blit(tile.image, camera.apply(tile))
        
        # Draw coins
        for coin in self.coins:
            screen.blit(coin.image, camera.apply(coin))

# ========================
# SOUND MANAGER (Sab sounds yahan se play honge)
# ========================

class SoundManager:
    """
    Sound effects aur voice audio manage karta hai
    """
    def __init__(self):
        self.sounds = {}
        self.voices = {}
        self.sound_enabled = True
        
        # Create simple sound effects using pygame
        try:
            # Jump sound (short beep)
            self.create_jump_sound()
            # Landing sound
            self.create_land_sound()
            # Coin collect sound
            self.create_coin_sound()
            # Death sound
            self.create_death_sound()
        except:
            print("⚠️ Sound creation failed, game will run without sounds")
            self.sound_enabled = False
    
    def create_jump_sound(self):
        """Jump sound create karta hai"""
        try:
            sound = pygame.mixer.Sound(buffer=self.generate_beep(440, 100))
            self.sounds['jump'] = sound
        except:
            pass
    
    def create_land_sound(self):
        """Landing sound create karta hai"""
        try:
            sound = pygame.mixer.Sound(buffer=self.generate_beep(220, 50))
            self.sounds['land'] = sound
        except:
            pass
    
    def create_coin_sound(self):
        """Coin collect sound create karta hai"""
        try:
            sound = pygame.mixer.Sound(buffer=self.generate_beep(880, 80))
            self.sounds['coin'] = sound
        except:
            pass
    
    def create_death_sound(self):
        """Death sound create karta hai"""
        try:
            sound = pygame.mixer.Sound(buffer=self.generate_beep(110, 200))
            self.sounds['death'] = sound
        except:
            pass
    
    def generate_beep(self, frequency, duration):
        """Simple beep sound generate karta hai"""
        sample_rate = 22050
        n_samples = int(round(duration * sample_rate / 1000))
        
        # Generate sine wave
        import math
        import array
        buf = array.array('h')
        
        for i in range(n_samples):
            value = int(32767.0 * math.sin(2.0 * math.pi * frequency * i / sample_rate))
            buf.append(value)
        
        return bytes(buf)
    
    def play(self, sound_name):
        """Sound play karta hai"""
        if self.sound_enabled and sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except:
                pass

# ========================
# GAME CLASS (Main game logic)
# ========================

class Game:
    """
    Main game class jo sab kuch manage karta hai
    """
    def __init__(self):
        # Screen setup
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("🎮 Professional Platformer Game 🎮")
        self.clock = pygame.time.Clock()
        
        # Game state
        self.running = True
        self.game_state = 'start'  # start, playing, level_complete, game_over
        self.current_level = 0
        self.score = 0
        
        # Sound manager
        self.sound_manager = SoundManager()
        
        # Font setup
        self.title_font = pygame.font.Font(None, 80)
        self.font = pygame.font.Font(None, 40)
        self.small_font = pygame.font.Font(None, 30)
        
        # Game objects (baad mein initialize honge)
        self.player = None
        self.level = None
        self.camera = None
        
        # Level definitions (simple se advanced tak)
        self.levels = self.create_levels()
    
    def create_levels(self):
        """Sab levels create karta hai"""
        levels = []
        
        # ===== LEVEL 1: Tutorial Level (Easy) =====
        level1 = [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 4, 0, 0, 0, 0, 0, 1, 1, 1],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 4, 0, 0, 0, 0, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ]
        levels.append(level1)
        
        # ===== LEVEL 2: Intermediate Level =====
        level2 = [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 4, 0, 0, 4, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ]
        levels.append(level2)
        
        # ===== LEVEL 3: Advanced Level =====
        level3 = [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 4, 0, 0, 4, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 4, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ]
        levels.append(level3)
        
        return levels
    
    def start_level(self, level_index):
        """Naya level start karta hai"""
        if level_index >= len(self.levels):
            # Sab levels complete!
            self.game_state = 'game_complete'
            return
        
        self.current_level = level_index
        level_data = self.levels[level_index]
        
        # Level create karo
        self.level = Level(level_data)
        
        # Player create karo
        self.player = Player(100, 100)
        
        # Camera create karo
        self.camera = Camera(self.level.width, self.level.height)
        
        self.game_state = 'playing'
    
    def restart_level(self):
        """Current level restart karta hai"""
        self.start_level(self.current_level)
    
    def handle_events(self):
        """User input aur events handle karta hai"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                # Start screen par
                if self.game_state == 'start':
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.start_level(0)
                
                # Game over screen par
                elif self.game_state == 'game_over':
                    if event.key == pygame.K_r:
                        self.restart_level()
                    elif event.key == pygame.K_ESCAPE:
                        self.game_state = 'start'
                        self.score = 0
                
                # Level complete screen par
                elif self.game_state == 'level_complete':
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.start_level(self.current_level + 1)
                
                # Game complete screen par
                elif self.game_state == 'game_complete':
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.score = 0
                        self.start_level(0)
                    elif event.key == pygame.K_ESCAPE:
                        self.game_state = 'start'
                        self.score = 0
                
                # Playing mode mein
                elif self.game_state == 'playing':
                    if event.key == pygame.K_r:
                        self.restart_level()
                    elif event.key == pygame.K_ESCAPE:
                        self.game_state = 'start'
                        self.score = 0
    
    def update(self):
        """Game state update karta hai"""
        if self.game_state == 'playing':
            # Player input handle karo
            action = self.player.handle_input()
            if action == 'jump':
                self.sound_manager.play('jump')
            
            # Player update karo aur collision check karo
            collision = self.player.update(self.level.tiles)
            
            if collision == 'land':
                self.sound_manager.play('land')
            elif collision == 'death':
                self.sound_manager.play('death')
                self.game_state = 'game_over'
            elif collision == 'goal':
                self.game_state = 'level_complete'
            
            # Coins collect karo
            collected_coins = self.player.collect_coin(self.level.coins)
            for coin in collected_coins:
                self.score += 10
                self.level.coins.remove(coin)
                self.sound_manager.play('coin')
            
            # Camera update karo
            self.camera.update(self.player)
            
            # Check agar player map se bahar gir gaya
            if self.player.rect.y > self.level.height:
                self.sound_manager.play('death')
                self.game_state = 'game_over'
    
    def draw(self):
        """Screen par sab kuch draw karta hai"""
        # Background
        self.screen.fill(SKY_BLUE)
        
        if self.game_state == 'start':
            self.draw_start_screen()
        
        elif self.game_state == 'playing':
            # Level draw karo
            self.level.draw(self.screen, self.camera)
            
            # Player draw karo
            self.screen.blit(self.player.image, self.camera.apply(self.player))
            
            # Score draw karo
            self.draw_hud()
        
        elif self.game_state == 'level_complete':
            self.draw_level_complete_screen()
        
        elif self.game_state == 'game_over':
            self.draw_game_over_screen()
        
        elif self.game_state == 'game_complete':
            self.draw_game_complete_screen()
        
        pygame.display.flip()
    
    def draw_start_screen(self):
        """Start screen draw karta hai"""
        # Title
        title = self.title_font.render("🎮 PLATFORMER GAME 🎮", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        
        # Add shadow
        shadow = self.title_font.render("🎮 PLATFORMER GAME 🎮", True, BLACK)
        shadow_rect = shadow.get_rect(center=(SCREEN_WIDTH // 2 + 3, 153))
        self.screen.blit(shadow, shadow_rect)
        self.screen.blit(title, title_rect)
        
        # Instructions
        instructions = [
            "CONTROLS:",
            "A/D or Arrow Keys - Move",
            "SPACE - Jump",
            "R - Restart Level",
            "ESC - Quit to Menu",
            "",
            "Press SPACE to Start!"
        ]
        
        y = 280
        for line in instructions:
            if line == "":
                y += 20
                continue
            
            if line == "CONTROLS:" or line == "Press SPACE to Start!":
                text = self.font.render(line, True, GOLD)
            else:
                text = self.small_font.render(line, True, WHITE)
            
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y))
            self.screen.blit(text, text_rect)
            y += 40
    
    def draw_hud(self):
        """HUD (Score, Level) draw karta hai"""
        # Score
        score_text = self.small_font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # Level
        level_text = self.small_font.render(f"Level: {self.current_level + 1}", True, WHITE)
        self.screen.blit(level_text, (10, 50))
        
        # Controls hint
        hint_text = self.small_font.render("R - Restart | ESC - Menu", True, GRAY)
        hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 20))
        self.screen.blit(hint_text, hint_rect)
    
    def draw_level_complete_screen(self):
        """Level complete screen draw karta hai"""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Title
        title = self.title_font.render("LEVEL COMPLETE! 🎉", True, GOLD)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(title, title_rect)
        
        # Score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 300))
        self.screen.blit(score_text, score_rect)
        
        # Next instruction
        if self.current_level < len(self.levels) - 1:
            next_text = self.font.render("Press SPACE for Next Level", True, GOLD)
        else:
            next_text = self.font.render("Press SPACE to Continue", True, GOLD)
        
        next_rect = next_text.get_rect(center=(SCREEN_WIDTH // 2, 400))
        self.screen.blit(next_text, next_rect)
    
    def draw_game_over_screen(self):
        """Game over screen draw karta hai"""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Title
        title = self.title_font.render("GAME OVER 💀", True, RED)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(title, title_rect)
        
        # Score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 300))
        self.screen.blit(score_text, score_rect)
        
        # Instructions
        restart_text = self.small_font.render("Press R to Restart", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, 380))
        self.screen.blit(restart_text, restart_rect)
        
        menu_text = self.small_font.render("Press ESC for Menu", True, WHITE)
        menu_rect = menu_text.get_rect(center=(SCREEN_WIDTH // 2, 420))
        self.screen.blit(menu_text, menu_rect)
    
    def draw_game_complete_screen(self):
        """Game complete screen draw karta hai (sab levels finish)"""
        # Background
        self.screen.fill((20, 20, 50))
        
        # Title
        title = self.title_font.render("🏆 YOU WON! 🏆", True, GOLD)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        # Congratulations
        congrats = self.font.render("All Levels Completed!", True, WHITE)
        congrats_rect = congrats.get_rect(center=(SCREEN_WIDTH // 2, 250))
        self.screen.blit(congrats, congrats_rect)
        
        # Final score
        score_text = self.title_font.render(f"Final Score: {self.score}", True, GOLD)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 330))
        self.screen.blit(score_text, score_rect)
        
        # Instructions
        play_again_text = self.small_font.render("Press SPACE to Play Again", True, WHITE)
        play_again_rect = play_again_text.get_rect(center=(SCREEN_WIDTH // 2, 450))
        self.screen.blit(play_again_text, play_again_rect)
        
        menu_text = self.small_font.render("Press ESC for Menu", True, WHITE)
        menu_rect = menu_text.get_rect(center=(SCREEN_WIDTH // 2, 490))
        self.screen.blit(menu_text, menu_rect)
    
    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

# ========================
# MAIN FUNCTION (Yahan se game start hota hai)
# ========================

def main():
    """Main function - Game ko start karta hai"""
    print("🎮 Starting Platformer Game...")
    print("=" * 50)
    print("Controls:")
    print("  A/D or Arrow Keys - Move Left/Right")
    print("  SPACE - Jump")
    print("  R - Restart Level")
    print("  ESC - Quit to Menu")
    print("=" * 50)
    
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
