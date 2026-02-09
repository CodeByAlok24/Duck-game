import pygame
import random
import sys
import math

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors - Duck Hunt Style
SKY_BLUE = (135, 206, 250)
GRASS_GREEN = (34, 139, 34)
TREE_GREEN = (0, 128, 0)
BROWN = (101, 67, 33)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Bird Shooting Game")

# Clock for controlling frame rate
clock = pygame.time.Clock()

# Font for score and text
font = pygame.font.Font(None, 36)

# Bird class
class Bird:
    def __init__(self):
        self.size = 50  # Make duck larger
        self.x = random.randint(50, SCREEN_WIDTH - 100)  # Start on screen
        self.y = random.randint(100, 250)  # Stay in sky area
        self.speed_x = random.uniform(2, 4) * random.choice([-1, 1])
        self.speed_y = random.uniform(0.5, 1.5) * random.choice([-1, 1])
        # Classic Duck Hunt colors - brown mallard duck
        self.body_color = (139, 69, 19)  # Brown
        self.head_color = (34, 139, 34)  # Dark green head (mallard)
        self.wing_color = (85, 107, 47)  # Darker green
        self.wing_phase = random.uniform(0, 2 * 3.14159)

    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y

        # Bounce off edges
        if self.x <= 0 or self.x >= SCREEN_WIDTH - self.size:
            self.speed_x *= -1
        if self.y <= 0 or self.y >= SCREEN_HEIGHT - self.size:
            self.speed_y *= -1

    def draw(self):
        center_x = int(self.x + self.size/2)
        center_y = int(self.y + self.size/2)
        
        # Duck body (brown, more elongated like real duck)
        body_width, body_height = 35, 20
        pygame.draw.ellipse(screen, BLACK, (center_x - body_width//2 - 1, center_y - body_height//2 - 1, body_width + 2, body_height + 2))  # Outline
        pygame.draw.ellipse(screen, self.body_color, (center_x - body_width//2, center_y - body_height//2, body_width, body_height))
        
        # Duck neck (connecting body to head)
        neck_x = center_x + body_width//3
        pygame.draw.rect(screen, self.body_color, (neck_x, center_y - 8, 8, 12))
        
        # Duck head (green mallard head)
        head_x = neck_x + 5
        head_y = center_y - 12
        pygame.draw.circle(screen, BLACK, (head_x, head_y), 11)  # Head outline
        pygame.draw.circle(screen, self.head_color, (head_x, head_y), 10)
        
        # Duck beak (orange/yellow)
        beak_points = [(head_x + 10, head_y), (head_x + 18, head_y - 2), (head_x + 18, head_y + 4), (head_x + 12, head_y + 2)]
        pygame.draw.polygon(screen, (255, 165, 0), beak_points)
        
        # Duck eye (black with white highlight)
        pygame.draw.circle(screen, BLACK, (head_x + 3, head_y - 3), 3)
        pygame.draw.circle(screen, WHITE, (head_x + 4, head_y - 4), 1)
        
        # Duck wings (animated, darker green)
        time_factor = pygame.time.get_ticks() * 0.015 + self.wing_phase
        wing_flap = abs(math.sin(time_factor)) * 8
        
        # Wing shapes (more realistic)
        wing_points_top = [
            (center_x - 5, center_y - 5),
            (center_x - 20, center_y - 15 - wing_flap),
            (center_x - 25, center_y - 8 - wing_flap),
            (center_x - 15, center_y + 2)
        ]
        wing_points_bottom = [
            (center_x - 5, center_y + 5),
            (center_x - 20, center_y + 15 + wing_flap),
            (center_x - 25, center_y + 8 + wing_flap),
            (center_x - 15, center_y - 2)
        ]
        
        pygame.draw.polygon(screen, BLACK, [(p[0]-1, p[1]-1) for p in wing_points_top])  # Wing outline
        pygame.draw.polygon(screen, self.wing_color, wing_points_top)
        pygame.draw.polygon(screen, BLACK, [(p[0]-1, p[1]-1) for p in wing_points_bottom])  # Wing outline
        pygame.draw.polygon(screen, self.wing_color, wing_points_bottom)
        
        # Duck tail
        tail_points = [
            (center_x - body_width//2, center_y),
            (center_x - body_width//2 - 10, center_y - 5),
            (center_x - body_width//2 - 8, center_y + 5)
        ]
        pygame.draw.polygon(screen, self.body_color, tail_points)

# Hunter (Man) class
class Hunter:
    def __init__(self):
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT - 140  # Position on grass
        self.width = 40
        self.height = 70
        self.speed = 3  # Reduced movement speed for less sensitivity

    def update(self, mouse_x):
        # Move hunter to follow mouse horizontally with larger dead zone
        dead_zone = 100  # Only move if cursor is far from hunter
        if mouse_x < self.x - dead_zone:
            self.x -= self.speed
        elif mouse_x > self.x + dead_zone:
            self.x += self.speed
        
        # Keep hunter within screen bounds
        self.x = max(50, min(SCREEN_WIDTH - 50, self.x))

    def draw(self, mouse_pos):
        mouse_x, mouse_y = mouse_pos
        
        # Calculate gun angle based on mouse position
        dx = mouse_x - self.x
        dy = mouse_y - (self.y - 5)
        gun_angle = math.atan2(dy, dx)
        
        # Draw man's legs (brown pants)
        pygame.draw.rect(screen, (101, 67, 33), (self.x - 10, self.y + 30, 8, 35))  # Left leg
        pygame.draw.rect(screen, (101, 67, 33), (self.x + 2, self.y + 30, 8, 35))   # Right leg
        pygame.draw.circle(screen, (50, 30, 20), (self.x - 6, self.y + 65), 4)      # Left boot
        pygame.draw.circle(screen, (50, 30, 20), (self.x + 6, self.y + 65), 4)      # Right boot
        
        # Draw man's torso (red/brown hunting jacket)
        body_rect = pygame.Rect(self.x - 12, self.y, 24, 35)
        pygame.draw.rect(screen, (139, 35, 35), body_rect)  # Torso
        pygame.draw.rect(screen, BLACK, body_rect, 1)  # Outline
        
        # Draw man's arms (dynamically positioned based on aim)
        # Left arm holding gun stock
        left_arm_x = self.x + math.cos(gun_angle) * 8
        left_arm_y = self.y + 5 + math.sin(gun_angle) * 8
        pygame.draw.circle(screen, (255, 220, 177), (self.x - 12, self.y + 10), 4)  # Left shoulder
        pygame.draw.line(screen, (255, 220, 177), (self.x - 12, self.y + 10), (int(left_arm_x), int(left_arm_y)), 5)
        
        # Right arm extended along gun
        right_arm_x = self.x + math.cos(gun_angle) * 20
        right_arm_y = self.y + math.sin(gun_angle) * 20
        pygame.draw.circle(screen, (255, 220, 177), (self.x + 12, self.y + 10), 4)  # Right shoulder
        pygame.draw.line(screen, (255, 220, 177), (self.x + 12, self.y + 10), (int(right_arm_x), int(right_arm_y)), 5)
        
        # Draw hunting rifle (rotated to point at cursor)
        gun_length = 35
        gun_end_x = self.x + math.cos(gun_angle) * gun_length
        gun_end_y = self.y - 5 + math.sin(gun_angle) * gun_length
        
        # Gun stock (at player position)
        stock_size = 8
        stock_x = self.x + math.cos(gun_angle) * 5
        stock_y = self.y - 5 + math.sin(gun_angle) * 5
        pygame.draw.circle(screen, (101, 67, 33), (int(stock_x), int(stock_y)), stock_size//2)
        
        # Gun barrel (line to cursor direction)
        pygame.draw.line(screen, (40, 40, 40), (int(stock_x), int(stock_y)), (int(gun_end_x), int(gun_end_y)), 4)
        pygame.draw.circle(screen, (60, 60, 60), (int(gun_end_x), int(gun_end_y)), 3)  # Barrel tip
        
        # Draw man's head (more detailed)
        # Neck
        pygame.draw.rect(screen, (255, 220, 177), (self.x - 3, self.y - 8, 6, 8))
        
        # Head (oval)
        pygame.draw.ellipse(screen, (255, 220, 177), (self.x - 8, self.y - 28, 16, 20))  # Face
        pygame.draw.ellipse(screen, (210, 180, 140), (self.x - 8, self.y - 28, 16, 20), 1)  # Face outline
        
        # Eyes
        pygame.draw.circle(screen, BLACK, (self.x - 3, self.y - 20), 2)  # Left eye
        pygame.draw.circle(screen, BLACK, (self.x + 3, self.y - 20), 2)  # Right eye
        
        # Nose
        pygame.draw.polygon(screen, (210, 180, 140), [(self.x, self.y - 18), (self.x - 2, self.y - 15), (self.x + 1, self.y - 15)])
        
        # Mouth
        pygame.draw.arc(screen, BLACK, (self.x - 4, self.y - 16, 8, 6), 3.14, 6.28, 1)
        
        # Hair (brown)
        pygame.draw.ellipse(screen, (70, 40, 20), (self.x - 9, self.y - 32, 18, 12))
        
        # Hunting cap/hat
        pygame.draw.rect(screen, (139, 69, 19), (self.x - 10, self.y - 32, 20, 4))  # Cap brim
        pygame.draw.ellipse(screen, (165, 42, 42), (self.x - 8, self.y - 38, 16, 10))  # Cap top

# Restart Button class
class RestartButton:
    def __init__(self):
        self.width = 150
        self.height = 50
        self.x = SCREEN_WIDTH - self.width - 20
        self.y = 20
        self.color = (0, 150, 0)  # Green
        self.hover_color = (0, 200, 0)  # Lighter green
        self.text_color = WHITE
        self.is_hovered = False
    
    def draw(self):
        # Draw button background
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, (self.x, self.y, self.width, self.height), border_radius=10)
        pygame.draw.rect(screen, WHITE, (self.x, self.y, self.width, self.height), 3, border_radius=10)
        
        # Draw button text
        button_font = pygame.font.Font(None, 32)
        text = button_font.render("RESTART (R)", True, self.text_color)
        text_rect = text.get_rect(center=(self.x + self.width//2, self.y + self.height//2))
        screen.blit(text, text_rect)
    
    def is_clicked(self, mouse_pos):
        mouse_x, mouse_y = mouse_pos
        return (self.x <= mouse_x <= self.x + self.width and 
                self.y <= mouse_y <= self.y + self.height)
    
    def update_hover(self, mouse_pos):
        self.is_hovered = self.is_clicked(mouse_pos)

# Bullet class
class Bullet:
    def __init__(self, x, y, target_x, target_y):
        self.x = x
        self.y = y
        self.speed = 10
        # Calculate direction towards target
        dx = target_x - x
        dy = target_y - y
        distance = (dx**2 + dy**2)**0.5
        if distance != 0:
            self.speed_x = (dx / distance) * self.speed
            self.speed_y = (dy / distance) * self.speed
        else:
            self.speed_x = 0
            self.speed_y = -self.speed

    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y

    def draw(self):
        pygame.draw.circle(screen, RED, (int(self.x), int(self.y)), 3)

    def is_off_screen(self):
        return self.x < 0 or self.x > SCREEN_WIDTH or self.y < 0 or self.y > SCREEN_HEIGHT

# Game variables
birds = []
bullets = []
score = 0
game_started = True  # Start game immediately
hunter = Hunter()  # Change from gun to hunter
restart_button = RestartButton()
bird_spawn_timer = 0
BIRD_SPAWN_DELAY = 3000  # 3 seconds delay between ducks
round_num = 1
shots_fired = 0
hits = 0
MAX_SHOTS = 3
MAX_HITS = 10  # Maximum score limit - 10 ducks to win
game_over = False
game_over_timer = 0
GAME_OVER_DELAY = 3000  # 3 seconds before auto restart
restart_timer = 0
game_won = False

# Create initial duck
birds.append(Bird())

# Main game loop
running = True
while running:
    # Duck Hunt style background
    screen.fill(SKY_BLUE)  # Blue sky
    
    # Draw grass ground with darker shade
    pygame.draw.rect(screen, GRASS_GREEN, (0, 350, SCREEN_WIDTH, SCREEN_HEIGHT - 350))
    
    # Draw flowers instead of trees (colorful and decorative)
    # Left flower cluster
    flower_positions = [(80, 320), (100, 310), (60, 315), (90, 335)]
    for fx, fy in flower_positions:
        # Flower stem
        pygame.draw.line(screen, (50, 150, 50), (fx, fy), (fx, fy + 30), 3)
        # Flower petals (red/pink/yellow variety)
        petal_colors = [(255, 80, 120), (255, 200, 50), (255, 100, 150), (200, 50, 200)]
        petal_color = petal_colors[flower_positions.index((fx, fy)) % len(petal_colors)]
        for angle in range(0, 360, 72):  # 5 petals
            petal_x = fx + math.cos(math.radians(angle)) * 12
            petal_y = fy + math.sin(math.radians(angle)) * 12
            pygame.draw.circle(screen, petal_color, (int(petal_x), int(petal_y)), 8)
        # Flower center
        pygame.draw.circle(screen, YELLOW, (fx, fy), 6)
        pygame.draw.circle(screen, (255, 200, 0), (fx, fy), 4)
    
    # Right flower cluster
    flower_positions_right = [(720, 315), (700, 325), (735, 305), (715, 335)]
    for fx, fy in flower_positions_right:
        # Flower stem
        pygame.draw.line(screen, (50, 150, 50), (fx, fy), (fx, fy + 30), 3)
        # Flower petals
        petal_colors = [(150, 100, 255), (255, 150, 200), (100, 200, 255), (255, 180, 100)]
        petal_color = petal_colors[flower_positions_right.index((fx, fy)) % len(petal_colors)]
        for angle in range(0, 360, 72):  # 5 petals
            petal_x = fx + math.cos(math.radians(angle)) * 12
            petal_y = fy + math.sin(math.radians(angle)) * 12
            pygame.draw.circle(screen, petal_color, (int(petal_x), int(petal_y)), 8)
        # Flower center
        pygame.draw.circle(screen, YELLOW, (fx, fy), 6)
        pygame.draw.circle(screen, (255, 200, 0), (fx, fy), 4)
    
    # Draw UI bar at bottom (Duck Hunt style)
    pygame.draw.rect(screen, BLACK, (0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100))
    
    # Draw restart button
    restart_button.update_hover(pygame.mouse.get_pos())
    restart_button.draw()
    
    # Round number
    round_text = font.render(f"R={round_num}", True, WHITE)
    screen.blit(round_text, (50, SCREEN_HEIGHT - 80))
    
    # Shots indicator
    shot_text = font.render("SHOT", True, WHITE)
    screen.blit(shot_text, (50, SCREEN_HEIGHT - 50))
    
    # Draw bullet indicators
    for i in range(MAX_SHOTS):
        color = WHITE if i < (MAX_SHOTS - shots_fired) else GRAY
        pygame.draw.rect(screen, color, (120 + i * 20, SCREEN_HEIGHT - 40, 15, 8))
    
    # Hit indicator with limit display
    hit_text = font.render(f"HIT {hits}/{MAX_HITS}", True, WHITE)
    screen.blit(hit_text, (250, SCREEN_HEIGHT - 80))
    
    # Hit progress bar with max limit
    bar_width = 200
    progress_width = min((hits / MAX_HITS) * bar_width, bar_width)
    pygame.draw.rect(screen, WHITE, (250, SCREEN_HEIGHT - 50, bar_width, 12), 2)  # Border
    if hits > 0:
        # Color gradient from red to green as approaching max
        progress_color = (255, min(255, int((hits / MAX_HITS) * 255)), 0)
        pygame.draw.rect(screen, progress_color, (252, SCREEN_HEIGHT - 48, int(progress_width) - 4, 8))
    
    # Score
    score_text = font.render("SCORE", True, WHITE)
    screen.blit(score_text, (600, SCREEN_HEIGHT - 80))
    score_value = font.render(f"{score:06d}", True, WHITE)
    screen.blit(score_value, (600, SCREEN_HEIGHT - 50))

    # Game is always running - move and draw birds
    for bird in birds[:]:
        bird.move()
        bird.draw()

        # Move and draw bullets
        for bullet in bullets[:]:
            bullet.move()
            bullet.draw()
            if bullet.is_off_screen():
                bullets.remove(bullet)

    # Update and draw hunter (follows mouse)
    mouse_pos = pygame.mouse.get_pos()
    hunter.update(mouse_pos[0])
    hunter.draw(mouse_pos)

    # Check if bird touches hunter (game over condition)
    if not game_over:
        for bird in birds[:]:
            # Check collision between bird and hunter
            bird_center_x = bird.x + bird.size/2
            bird_center_y = bird.y + bird.size/2
            distance_to_hunter = ((bird_center_x - hunter.x)**2 + (bird_center_y - hunter.y)**2)**0.5
            
            if distance_to_hunter < 40:  # Collision threshold
                game_over = True
                game_over_timer = pygame.time.get_ticks()
                break

    # Check collisions
    for bird in birds[:]:
        for bullet in bullets[:]:
            distance = ((bird.x + bird.size/2 - bullet.x)**2 + (bird.y + bird.size/2 - bullet.y)**2)**0.5
            if distance < bird.size/2:
                birds.remove(bird)
                bullets.remove(bullet)
                score += 500
                hits += 1
                bird_spawn_timer = pygame.time.get_ticks()  # Start timer for next duck
                
                # Check if player won (reached max hits)
                if hits >= MAX_HITS:
                    game_won = True
                    game_over_timer = pygame.time.get_ticks()
                break

    # Round progression and reload logic
    if shots_fired >= MAX_SHOTS:
        # All shots used - reload after 2 seconds
        if pygame.time.get_ticks() - bird_spawn_timer > 2000:
            shots_fired = 0  # Reload shots
            if len(birds) == 0:
                round_num += 1
                bird_spawn_timer = pygame.time.get_ticks()
    
    # Spawn new duck continuously (only if not won)
    if len(birds) == 0 and not game_won:
        if pygame.time.get_ticks() - bird_spawn_timer > BIRD_SPAWN_DELAY:
            birds.append(Bird())
            bird_spawn_timer = 0

    # Draw crosshair
    mouse_x, mouse_y = pygame.mouse.get_pos()
    pygame.draw.line(screen, BLACK, (mouse_x - 10, mouse_y), (mouse_x + 10, mouse_y), 2)
    pygame.draw.line(screen, BLACK, (mouse_x, mouse_y - 10), (mouse_x, mouse_y + 10), 2)
    
    # Show reload message when out of shots with professional styling
    if shots_fired >= MAX_SHOTS and not game_over and not game_won:
        reload_font = pygame.font.Font(None, 42)
        reload_text = reload_font.render("⟳ RELOADING...", True, (255, 215, 0))
        # Add shadow effect
        shadow = reload_font.render("⟳ RELOADING...", True, BLACK)
        screen.blit(shadow, (SCREEN_WIDTH//2 - reload_text.get_width()//2 + 2, 102))
        screen.blit(reload_text, (SCREEN_WIDTH//2 - reload_text.get_width()//2, 100))
    
    # Game over or victory screen
    if game_over or game_won:
        # Professional overlay with transparency
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 20))
        screen.blit(overlay, (0, 0))
        
        # Decorative border
        border_rect = pygame.Rect(150, 100, SCREEN_WIDTH - 300, SCREEN_HEIGHT - 250)
        pygame.draw.rect(screen, (255, 215, 0), border_rect, 5, border_radius=15)
        pygame.draw.rect(screen, (255, 255, 255), border_rect, 2, border_radius=15)
        
        if game_won:
            # Victory screen
            title_font = pygame.font.Font(None, 90)
            title_text = title_font.render("★ VICTORY! ★", True, (255, 215, 0))
            title_shadow = title_font.render("★ VICTORY! ★", True, (100, 80, 0))
            screen.blit(title_shadow, (SCREEN_WIDTH//2 - title_text.get_width()//2 + 3, 133))
            screen.blit(title_text, (SCREEN_WIDTH//2 - title_text.get_width()//2, 130))
            
            # Success message
            msg_font = pygame.font.Font(None, 45)
            msg_text = msg_font.render("Perfect Hunting!", True, (100, 255, 100))
            screen.blit(msg_text, (SCREEN_WIDTH//2 - msg_text.get_width()//2, 220))
        else:
            # Game over screen
            title_font = pygame.font.Font(None, 90)
            title_text = title_font.render("GAME OVER", True, (255, 80, 80))
            title_shadow = title_font.render("GAME OVER", True, (100, 20, 20))
            screen.blit(title_shadow, (SCREEN_WIDTH//2 - title_text.get_width()//2 + 3, 133))
            screen.blit(title_text, (SCREEN_WIDTH//2 - title_text.get_width()//2, 130))
            
            # Death message
            msg_font = pygame.font.Font(None, 45)
            msg_text = msg_font.render("Duck Got You!", True, (255, 180, 180))
            screen.blit(msg_text, (SCREEN_WIDTH//2 - msg_text.get_width()//2, 220))
        
        # Stats panel
        stats_y = 290
        stats_font = pygame.font.Font(None, 42)
        
        # Ducks hit
        hit_stat = stats_font.render(f"Ducks Hit: {hits}/{MAX_HITS}", True, WHITE)
        screen.blit(hit_stat, (SCREEN_WIDTH//2 - hit_stat.get_width()//2, stats_y))
        
        # Final score with icon
        score_stat = stats_font.render(f"Score: {score:,}", True, YELLOW)
        screen.blit(score_stat, (SCREEN_WIDTH//2 - score_stat.get_width()//2, stats_y + 50))
        
        # Restart countdown with professional styling
        time_left = (GAME_OVER_DELAY - (pygame.time.get_ticks() - game_over_timer)) // 1000 + 1
        if time_left > 0:
            countdown_font = pygame.font.Font(None, 38)
            countdown_text = countdown_font.render(f"Auto restart in {time_left}s", True, (200, 200, 200))
            screen.blit(countdown_text, (SCREEN_WIDTH//2 - countdown_text.get_width()//2, 410))
        
        # Auto restart after delay
        if pygame.time.get_ticks() - game_over_timer > GAME_OVER_DELAY:
            # Restart game
            birds = [Bird()]
            bullets = []
            score = 0
            round_num = 1
            shots_fired = 0
            hits = 0
            bird_spawn_timer = 0
            game_over = False
            game_won = False
            hunter.x = SCREEN_WIDTH // 2

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_r:
                # Restart game
                birds = [Bird()]
                bullets = []
                score = 0
                round_num = 1
                shots_fired = 0
                hits = 0
                bird_spawn_timer = 0
                game_over = False
                game_won = False
                hunter.x = SCREEN_WIDTH // 2
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Check restart button click
            if restart_button.is_clicked(pygame.mouse.get_pos()):
                # Restart game
                birds = [Bird()]
                bullets = []
                score = 0
                round_num = 1
                shots_fired = 0
                hits = 0
                bird_spawn_timer = 0
                game_over = False
                game_won = False
                hunter.x = SCREEN_WIDTH // 2
            # Shoot bullet (limit shots per round)
            elif shots_fired < MAX_SHOTS and len(birds) > 0 and not game_over and not game_won:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                bullets.append(Bullet(hunter.x, hunter.y - 10, mouse_x, mouse_y))  # Shoot from hunter position
                shots_fired += 1

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()