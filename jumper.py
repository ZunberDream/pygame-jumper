import pygame
import sys
import random

pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Jumper")
clock = pygame.time.Clock()

running = True

levels = [
    {
        "spawn": {"x": 100.0, "y": 500.0},
        "goal": {"x": 1100, "y": 480, "width": 80, "height": 120, "color": (0, 200, 0)},
        "tiles": [
            {"x": 0, "y": 600, "width": 1300, "height": 200, "color": (50, 50, 50)},
        ]
    },

    {
        "spawn": {"x": 100.0, "y": 500.0},
        "goal": {"x": 1080, "y": 480, "width": 80, "height": 120, "color": (0, 200, 0)},
        "tiles": [
            {"x": 0, "y": 600, "width": 500, "height": 200, "color": (50, 50, 50)},
            {"x": 700, "y": 600, "width": 600, "height": 200, "color": (50, 50, 50)},
        ]
    },

    {
        "spawn": {"x": 80.0, "y": 500.0},
        "goal": {"x": 1160, "y": 260, "width": 80, "height": 120, "color": (0, 200, 0)},
        "tiles": [
            {"x": 0, "y": 600, "width": 250, "height": 200, "color": (50, 50, 50)},
            {"x": 380, "y": 520, "width": 120, "height": 30, "color": (60, 60, 60)},
            {"x": 620, "y": 450, "width": 120, "height": 30, "color": (60, 60, 60)},
            {"x": 860, "y": 380, "width": 120, "height": 30, "color": (60, 60, 60)},
            {"x": 1080, "y": 380, "width": 220, "height": 200, "color": (50, 50, 50)},
        ]
    },

    {
        "spawn": {"x": 100.0, "y": 500.0},
        "goal": {"x": 1150, "y": 330, "width": 80, "height": 120, "color": (0, 200, 0)},
        "tiles": [
            {"x": 0, "y": 600, "width": 300, "height": 200, "color": (50, 50, 50)},
            {"x": 450, "y": 480, "width": 150, "height": 150, "color": (60, 60, 60)},
            {"x": 750, "y": 600, "width": 150, "height": 200, "color": (50, 50, 50)}, 
            {"x": 1050, "y": 450, "width": 250, "height": 200, "color": (60, 60, 60)},
        ]
    },

    {
        "spawn": {"x": 100.0, "y": 500.0},
        "goal": {"x": 1150, "y": 280, "width": 80, "height": 120, "color": (0, 200, 0)},
        "tiles": [
            {"x": 0, "y": 600, "width": 250, "height": 200, "color": (50, 50, 50)},
            {"x": 350, "y": 550, "width": 60, "height": 30, "color": (60, 60, 60)},
            {"x": 510, "y": 500, "width": 60, "height": 30, "color": (60, 60, 60)},
            {"x": 670, "y": 450, "width": 60, "height": 30, "color": (60, 60, 60)},
            {"x": 830, "y": 400, "width": 60, "height": 30, "color": (60, 60, 60)},
            {"x": 1000, "y": 400, "width": 300, "height": 200, "color": (50, 50, 50)},
        ]
    },

    {
        "spawn": {"x": 100.0, "y": 500.0},
        "goal": {"x": 1100, "y": 480, "width": 80, "height": 120, "color": (0, 200, 0)},
        "tiles": [
            {"x": 0, "y": 600, "width": 600, "height": 200, "color": (50, 50, 50)},  
            {"x": 850, "y": 600, "width": 450, "height": 200, "color": (50, 50, 50)},  
        ]
    },

    {
        "spawn": {"x": 100.0, "y": 500.0},
        "goal": {"x": 1150, "y": 360, "width": 80, "height": 120, "color": (0, 200, 0)},
        "tiles": [
            {"x": 0, "y": 600, "width": 200, "height": 200, "color": (50, 50, 50)},
            {"x": 350, "y": 600, "width": 150, "height": 200, "color": (50, 50, 50)}, 
            {"x": 650, "y": 480, "width": 150, "height": 150, "color": (60, 60, 60)}, 
            {"x": 900, "y": 480, "width": 60, "height": 30, "color": (70, 70, 70)},  
            {"x": 1050, "y": 480, "width": 250, "height": 200, "color": (50, 50, 50)},
        ]
    },

    {
        "spawn": {"x": 100.0, "y": 600.0},   # 640 - 40
        "goal": {"x": 1000, "y": 50, "width": 80, "height": 120, "color": (0, 200, 0)}, 
        "tiles": [
            {"x": 0, "y": 640, "width": 1280, "height": 80, "color": (50, 50, 50)},
            {"x": 400, "y": 480, "width": 880, "height": 45, "color": (50, 50, 50)},
            {"x": 0, "y": 325, "width": 900, "height": 45, "color": (50, 50, 50)},
            {"x": 400, "y": 170, "width": 880, "height": 45, "color": (50, 50, 50)},
        ]
    },

    {
        "spawn": {"x": 1180.0, "y": 600.0},
        "goal": {"x": 200, "y": 50, "width": 80, "height": 120, "color": (0, 200, 0)},  
        "tiles": [
            {"x": 0, "y": 640, "width": 1280, "height": 80, "color": (50, 50, 50)},
            {"x": 0, "y": 480, "width": 880, "height": 45, "color": (50, 50, 50)},       
            {"x": 380, "y": 325, "width": 900, "height": 45, "color": (50, 50, 50)},    
            {"x": 0, "y": 170, "width": 880, "height": 45, "color": (50, 50, 50)},    
        ]
    },

    {
        "spawn": {"x": 100.0, "y": 600.0},
        "goal": {"x": 600, "y": 50, "width": 80, "height": 120, "color": (0, 200, 0)},  
        "tiles": [
            {"x": 0, "y": 640, "width": 1280, "height": 80, "color": (50, 50, 50)},
            {"x": 380, "y": 480, "width": 900, "height": 45, "color": (50, 50, 50)},
            {"x": 0, "y": 325, "width": 900, "height": 45, "color": (50, 50, 50)},
            {"x": 320, "y": 170, "width": 640, "height": 45, "color": (50, 50, 50)},
        ]
    },
]

level_index = 0


class Player:
    def __init__(self):
        self.x = 0.0
        self.y = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.on_land = False
        self.coyote = 0
        self.jump_buffer = 0
        self.jump_held = False
        self.squash_x = 1.0
        self.squash_y = 1.0
        self.was_on_land = False
        self.particles = []

    def update_physics(self, current_tiles, goal, p):
        global level_index, running
        self.was_on_land = self.on_land

        keys = pygame.key.get_pressed()
        move = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            move -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            move += 1

        accel = p["accel"] if self.on_land else p["accel"] * p["air_control"]
        if move:
            self.vx += move * accel
            self.vx = max(-p["speed_x_max"], min(p["speed_x_max"], self.vx))
        else:
            friction = p["friction"] if self.on_land else 0.92
            self.vx *= friction
            if abs(self.vx) < 0.1:
                self.vx = 0.0

        jump_key = keys[pygame.K_UP] or keys[pygame.K_w]
        if jump_key and not self.jump_held:
            self.jump_buffer = p["jump_buffer_frames"]
        self.jump_held = jump_key

        if self.jump_buffer > 0:
            self.jump_buffer -= 1
        if self.on_land:
            self.coyote = p["coyote_frames"]
        elif self.coyote > 0:
            self.coyote -= 1

        if self.jump_buffer > 0 and (self.on_land or self.coyote > 0):
            self.vy = p["jump_speed"]
            self.on_land = False
            self.coyote = 0
            self.jump_buffer = 0
            self.squash_x = 0.7
            self.squash_y = 1.3

        if self.vy < 0:
            self.vy += p["gravity_up"]
        else:
            self.vy += p["gravity_down"]
        self.vy = min(self.vy, p["max_fall"])

        if not self.jump_held and self.vy < 0:
            self.vy *= 0.5

        self.on_land = False
        for _ in range(p["sub_steps"]):
            dx = self.vx / p["sub_steps"]
            dy = self.vy / p["sub_steps"]

            self.x += dx
            player_rect = pygame.Rect(self.x - 25, self.y - 100, 50, 100)
            for t in current_tiles:
                tile_rect = pygame.Rect(t["x"], t["y"], t["width"], t["height"])
                if player_rect.colliderect(tile_rect):
                    if dx > 0:
                        self.x = tile_rect.left - 25
                    elif dx < 0:
                        self.x = tile_rect.right + 25
                    self.vx = 0
                    player_rect = pygame.Rect(self.x - 25, self.y - 100, 50, 100)

            self.y += dy
            player_rect = pygame.Rect(self.x - 25, self.y - 100, 50, 100)
            for t in current_tiles:
                tile_rect = pygame.Rect(t["x"], t["y"], t["width"], t["height"])
                if player_rect.colliderect(tile_rect):
                    if dy > 0:
                        self.y = tile_rect.top
                        self.vy = 0
                        self.on_land = True
                    elif dy < 0:
                        self.y = tile_rect.bottom + 100
                        self.vy = 0
                    player_rect = pygame.Rect(self.x - 25, self.y - 100, 50, 100)

        if goal:
            goal_rect = pygame.Rect(goal["x"], goal["y"], goal["width"], goal["height"])
            player_rect = pygame.Rect(self.x - 25, self.y - 100, 50, 100)
            if player_rect.colliderect(goal_rect):
                level_index += 1
                if level_index >= len(levels):
                    print("🎉 全部关卡通关！")
                    running = False
                else:
                    self.load_level(levels[level_index]["spawn"])

        if not self.was_on_land and self.on_land:
            self.squash_x = 1.4
            self.squash_y = 0.6
            for _ in range(8):
                self.particles.append({
                    'x': self.x, 'y': self.y,
                    'vx': random.uniform(-3, 3),
                    'vy': random.uniform(-2, 0),
                    'life': 1.0
                })

        self.squash_x += (1.0 - self.squash_x) * 0.2
        self.squash_y += (1.0 - self.squash_y) * 0.2

        for pt in self.particles:
            pt['x'] += pt['vx']
            pt['y'] += pt['vy']
            pt['vy'] += 0.2
            pt['life'] -= 0.05
        self.particles = [pt for pt in self.particles if pt['life'] > 0]

        if self.y > 900:
            self.reset_to_spawn()

    def reset_to_spawn(self):
        global level_index
        if level_index < len(levels):
            self.load_level(levels[level_index]["spawn"])
        else:
            self.x, self.y = 650.0, 400.0
            self.vx = self.vy = 0.0
            self.on_land = False

    def load_level(self, spawn):
        self.x = spawn["x"]
        self.y = spawn["y"]
        self.vx = 0.0
        self.vy = 0.0
        self.on_land = False
        self.particles.clear()

    def draw(self, surface):
        for pt in self.particles:
            size = int(8 * pt['life'])
            if size <= 0:
                continue
            p_rect = pygame.Rect(int(pt['x']) - size // 2, int(pt['y']) - size // 2, size, size)
            pygame.draw.rect(surface, (200, 200, 200), p_rect)

        w = int(50 * self.squash_x)
        h = int(100 * self.squash_y)
        rect = pygame.Rect(int(self.x) - w // 2, int(self.y) - h, w, h)
        pygame.draw.rect(surface, (0, 0, 255), rect)

physics = {
    "speed_x_max": 5.0,
    "gravity_up": 0.8,
    "gravity_down": 1.8,
    "max_fall": 22.0,
    "jump_speed": -20.0,
    "accel": 0.6,
    "friction": 0.5,
    "air_control": 0.35,
    "sub_steps": 4,
    "coyote_frames": 8,
    "jump_buffer_frames": 8,
}

def handle_input(event):
    global running
    if event.type == pygame.QUIT:
        running = False

def draw_current_level():
    if level_index >= len(levels):
        return
    lvl = levels[level_index]
    for tile in lvl["tiles"]:
        pygame.draw.rect(screen, tile["color"],(tile["x"], tile["y"], tile["width"], tile["height"]))
    g = lvl["goal"]
    pygame.draw.rect(screen, g["color"],(g["x"], g["y"], g["width"], g["height"]))


def player_run(player):
    if level_index >= len(levels):
        return
    lvl = levels[level_index]
    player.update_physics(lvl["tiles"], lvl["goal"], physics)
    player.draw(screen)

def tiaoshi():
    # global level_index
    # x = int(input())
    # level_index = x
    pass

player = Player()
if levels:
    player.load_level(levels[0]["spawn"])
else:
    print("错误: levels 为空，无可用关卡")
    running = False

while running:
    for event in pygame.event.get():
        handle_input(event)
    screen.fill((0, 0, 0))
    draw_current_level()
    player_run(player)
    tiaoshi()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()