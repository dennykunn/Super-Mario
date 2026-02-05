"""
Super Mario - Python Version
Game platformer klasik dengan Pygame
"""

import pygame
import sys
import random

# Inisialisasi Pygame
pygame.init()

# Konstanta
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
GRAVITY = 0.6
JUMP_STRENGTH = -14
PLAYER_SPEED = 5

# Warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 120, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
ORANGE = (255, 165, 0)
SKY_BLUE = (135, 206, 235)
BRICK_COLOR = (205, 92, 0)
GROUND_COLOR = (139, 90, 43)

# Setup layar
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Super Mario - Python Version")
clock = pygame.time.Clock()

# Font
font_large = pygame.font.Font(None, 74)
font_medium = pygame.font.Font(None, 48)
font_small = pygame.font.Font(None, 36)


class Player(pygame.sprite.Sprite):
    """Kelas untuk karakter Mario"""
    
    def __init__(self, x, y):
        super().__init__()
        self.width = 40
        self.height = 50
        self.image = pygame.Surface((self.width, self.height))
        self.draw_mario()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.facing_right = True
        self.lives = 3
        self.score = 0
        self.coins = 0
        self.invincible = False
        self.invincible_timer = 0
        
    def draw_mario(self):
        """Menggambar karakter Mario"""
        self.image.fill((0, 0, 0, 0))
        self.image.set_colorkey(BLACK)
        
        # Topi merah
        pygame.draw.rect(self.image, RED, (8, 0, 24, 10))
        pygame.draw.rect(self.image, RED, (4, 10, 32, 8))
        
        # Wajah
        pygame.draw.rect(self.image, (255, 200, 150), (8, 18, 24, 15))
        
        # Mata
        pygame.draw.rect(self.image, BLACK, (12, 22, 4, 4))
        pygame.draw.rect(self.image, BLACK, (24, 22, 4, 4))
        
        # Kumis
        pygame.draw.rect(self.image, BROWN, (10, 28, 20, 3))
        
        # Baju merah
        pygame.draw.rect(self.image, RED, (8, 33, 24, 10))
        
        # Overall biru
        pygame.draw.rect(self.image, BLUE, (4, 38, 32, 12))
        
    def update(self, platforms, enemies, coins, mystery_blocks):
        """Update posisi dan status player"""
        keys = pygame.key.get_pressed()
        
        # Gerakan horizontal
        self.vel_x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -PLAYER_SPEED
            self.facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = PLAYER_SPEED
            self.facing_right = True
            
        # Lompat
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.vel_y = JUMP_STRENGTH
            self.on_ground = False
            
        # Gravitasi
        self.vel_y += GRAVITY
        if self.vel_y > 15:
            self.vel_y = 15
            
        # Update posisi horizontal
        self.rect.x += self.vel_x
        
        # Cek tabrakan horizontal dengan platform
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_x > 0:
                    self.rect.right = platform.rect.left
                elif self.vel_x < 0:
                    self.rect.left = platform.rect.right
                    
        # Update posisi vertikal
        self.rect.y += self.vel_y
        self.on_ground = False
        
        # Cek tabrakan vertikal dengan platform
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.rect.top = platform.rect.bottom
                    self.vel_y = 0
                    # Cek mystery block
                    if isinstance(platform, MysteryBlock) and not platform.hit:
                        platform.hit = True
                        platform.activate()
                        self.score += 100
                        self.coins += 1
                        
        # Batasi posisi layar
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            
        # Cek jatuh dari layar
        if self.rect.top > SCREEN_HEIGHT:
            self.lives -= 1
            self.reset_position()
            
        # Cek tabrakan dengan musuh
        if not self.invincible:
            for enemy in enemies:
                if self.rect.colliderect(enemy.rect):
                    # Cek apakah menginjak musuh
                    if self.vel_y > 0 and self.rect.bottom < enemy.rect.centery + 10:
                        enemy.kill()
                        self.vel_y = JUMP_STRENGTH / 2
                        self.score += 100
                    else:
                        self.lives -= 1
                        self.invincible = True
                        self.invincible_timer = 120
                        self.reset_position()
                        
        # Update invincibility
        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False
                
        # Cek koin
        for coin in coins:
            if self.rect.colliderect(coin.rect):
                coin.kill()
                self.coins += 1
                self.score += 50
                
    def reset_position(self):
        """Reset posisi player"""
        self.rect.x = 100
        self.rect.y = SCREEN_HEIGHT - 120
        self.vel_x = 0
        self.vel_y = 0


class Platform(pygame.sprite.Sprite):
    """Kelas untuk platform/tanah"""
    
    def __init__(self, x, y, width, height, platform_type="ground"):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.platform_type = platform_type
        
        if platform_type == "ground":
            self.draw_ground(width, height)
        elif platform_type == "brick":
            self.draw_brick(width, height)
        elif platform_type == "pipe":
            self.draw_pipe(width, height)
        else:
            self.image.fill(BROWN)
            
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
    def draw_ground(self, width, height):
        """Menggambar tanah"""
        self.image.fill(GROUND_COLOR)
        # Tambah tekstur
        for i in range(0, width, 40):
            pygame.draw.line(self.image, BROWN, (i, 0), (i + 20, height), 2)
        pygame.draw.rect(self.image, GREEN, (0, 0, width, 10))
        
    def draw_brick(self, width, height):
        """Menggambar bata"""
        self.image.fill(BRICK_COLOR)
        # Pola bata
        brick_width = 20
        brick_height = height // 2
        for row in range(2):
            offset = brick_width // 2 if row % 2 else 0
            for col in range(-1, width // brick_width + 1):
                x = col * brick_width + offset
                y = row * brick_height
                pygame.draw.rect(self.image, BLACK, (x, y, brick_width, brick_height), 1)
                
    def draw_pipe(self, width, height):
        """Menggambar pipa"""
        self.image.fill(GREEN)
        pygame.draw.rect(self.image, (0, 200, 0), (5, 0, width - 10, height))
        pygame.draw.rect(self.image, (0, 150, 0), (0, 0, width, 20))


class MysteryBlock(Platform):
    """Kelas untuk blok mystery (?)"""
    
    def __init__(self, x, y):
        super().__init__(x, y, 40, 40, "mystery")
        self.hit = False
        self.draw_mystery()
        
    def draw_mystery(self):
        """Menggambar blok mystery"""
        if self.hit:
            self.image.fill(BROWN)
        else:
            self.image.fill(YELLOW)
            pygame.draw.rect(self.image, ORANGE, (0, 0, 40, 40), 3)
            # Tanda tanya
            font = pygame.font.Font(None, 36)
            text = font.render("?", True, WHITE)
            text_rect = text.get_rect(center=(20, 20))
            self.image.blit(text, text_rect)
            
    def activate(self):
        """Aktifkan blok"""
        self.hit = True
        self.image.fill(BROWN)
        pygame.draw.rect(self.image, (100, 50, 0), (0, 0, 40, 40), 2)


class Enemy(pygame.sprite.Sprite):
    """Kelas untuk musuh (Goomba)"""
    
    def __init__(self, x, y, left_bound, right_bound):
        super().__init__()
        self.width = 35
        self.height = 35
        self.image = pygame.Surface((self.width, self.height))
        self.draw_goomba()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vel_x = 1.5
        self.left_bound = left_bound
        self.right_bound = right_bound
        
    def draw_goomba(self):
        """Menggambar Goomba"""
        self.image.fill(BLACK)
        self.image.set_colorkey(BLACK)
        
        # Kepala
        pygame.draw.ellipse(self.image, BROWN, (2, 0, 31, 25))
        
        # Mata
        pygame.draw.ellipse(self.image, WHITE, (6, 8, 10, 10))
        pygame.draw.ellipse(self.image, WHITE, (19, 8, 10, 10))
        pygame.draw.ellipse(self.image, BLACK, (9, 10, 5, 6))
        pygame.draw.ellipse(self.image, BLACK, (22, 10, 5, 6))
        
        # Kaki
        pygame.draw.ellipse(self.image, (100, 50, 0), (2, 22, 14, 13))
        pygame.draw.ellipse(self.image, (100, 50, 0), (19, 22, 14, 13))
        
    def update(self):
        """Update posisi musuh"""
        self.rect.x += self.vel_x
        
        if self.rect.left <= self.left_bound or self.rect.right >= self.right_bound:
            self.vel_x = -self.vel_x


class Coin(pygame.sprite.Sprite):
    """Kelas untuk koin"""
    
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill(BLACK)
        self.image.set_colorkey(BLACK)
        pygame.draw.ellipse(self.image, YELLOW, (0, 0, 20, 20))
        pygame.draw.ellipse(self.image, ORANGE, (5, 5, 10, 10))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.float_offset = 0
        self.original_y = y
        
    def update(self):
        """Animasi mengambang"""
        self.float_offset += 0.1
        self.rect.y = self.original_y + int(3 * pygame.math.Vector2(0, 1).rotate(self.float_offset * 50).y)


class Cloud(pygame.sprite.Sprite):
    """Kelas untuk awan dekoratif"""
    
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((80, 40))
        self.image.fill(SKY_BLUE)
        self.image.set_colorkey(SKY_BLUE)
        pygame.draw.ellipse(self.image, WHITE, (0, 15, 30, 25))
        pygame.draw.ellipse(self.image, WHITE, (20, 5, 40, 35))
        pygame.draw.ellipse(self.image, WHITE, (50, 15, 30, 25))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y


class Game:
    """Kelas utama game"""
    
    def __init__(self):
        self.state = "menu"
        self.player = None
        self.platforms = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.clouds = pygame.sprite.Group()
        self.all_sprites = pygame.sprite.Group()
        self.level = 1
        self.high_score = 0
        
    def create_level(self):
        """Buat level game"""
        self.platforms.empty()
        self.enemies.empty()
        self.coins.empty()
        self.clouds.empty()
        self.all_sprites.empty()
        
        # Ground level = SCREEN_HEIGHT - 50 = 550
        # Player height = 50, jadi player berdiri di y = 500
        # Jump height dengan v=-14, g=0.6: h = v²/2g = 196/1.2 = 163 pixel
        # Jadi bisa mencapai y = 500 - 163 = 337
        
        # Player
        self.player = Player(100, SCREEN_HEIGHT - 120)
        self.all_sprites.add(self.player)
        
        # Tanah utama
        ground = Platform(0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50, "ground")
        self.platforms.add(ground)
        self.all_sprites.add(ground)
        
        # Platform bertingkat (mudah dicapai dengan lompatan)
        # Level 1: Dekat tanah (gap ~100 pixel dari ground = y 450)
        platform_positions = [
            (100, 450, 120, 25, "brick"),
            (300, 450, 100, 25, "brick"),
            (550, 450, 120, 25, "brick"),
            
            # Level 2: Medium height (y 370, bisa dari level 1)
            (180, 370, 120, 25, "brick"),
            (420, 370, 120, 25, "brick"),
            (650, 390, 100, 25, "brick"),
            
            # Level 3: Higher (y 290, bisa dari level 2)
            (300, 290, 120, 25, "brick"),
            (550, 310, 100, 25, "brick"),
        ]
        
        for pos in platform_positions:
            plat = Platform(pos[0], pos[1], pos[2], pos[3], pos[4])
            self.platforms.add(plat)
            self.all_sprites.add(plat)
            
        # Mystery blocks - posisi tinggi dengan ruang cukup di bawahnya
        mystery_positions = [
            (140, 370),  # Di atas platform level 1
            (340, 290),  # Di atas platform level 2
            (580, 310),  # Di atas platform level 2
        ]
        for pos in mystery_positions:
            block = MysteryBlock(pos[0], pos[1])
            self.platforms.add(block)
            self.all_sprites.add(block)
            
        # Pipa (lebih pendek)
        pipe = Platform(720, SCREEN_HEIGHT - 100, 60, 50, "pipe")
        self.platforms.add(pipe)
        self.all_sprites.add(pipe)
        
        # Musuh - di tanah dan platform
        enemy_positions = [
            (250, SCREEN_HEIGHT - 85, 100, 400),
            (500, SCREEN_HEIGHT - 85, 400, 650),
            (450, 335, 420, 540),  # Di platform level 2
        ]
        
        for pos in enemy_positions:
            enemy = Enemy(pos[0], pos[1], pos[2], pos[3])
            self.enemies.add(enemy)
            self.all_sprites.add(enemy)
            
        # Koin - tersebar di udara dan platform
        coin_positions = [
            # Di atas platform level 1
            (120, 420), (160, 420),
            (320, 420), (360, 420),
            (570, 420), (610, 420),
            # Di atas platform level 2
            (200, 340), (240, 340),
            (440, 340), (480, 340),
            # Di udara (jalur lompat)
            (350, 250), (390, 250),
            # Dekat tanah
            (450, 510), (490, 510),
        ]
        
        for pos in coin_positions:
            coin = Coin(pos[0], pos[1])
            self.coins.add(coin)
            self.all_sprites.add(coin)
            
        # Awan
        cloud_positions = [(50, 50), (200, 80), (400, 40), (600, 70), (750, 30)]
        for pos in cloud_positions:
            cloud = Cloud(pos[0], pos[1])
            self.clouds.add(cloud)
            
    def draw_menu(self):
        """Gambar menu utama"""
        screen.fill(SKY_BLUE)
        
        # Judul
        title = font_large.render("SUPER MARIO", True, RED)
        title_shadow = font_large.render("SUPER MARIO", True, BLACK)
        screen.blit(title_shadow, (SCREEN_WIDTH // 2 - title.get_width() // 2 + 3, 103))
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 100))
        
        subtitle = font_medium.render("Python Version", True, WHITE)
        screen.blit(subtitle, (SCREEN_WIDTH // 2 - subtitle.get_width() // 2, 180))
        
        # Instruksi
        instructions = [
            "Tekan SPACE untuk mulai",
            "",
            "Kontrol:",
            "Arrow Keys / WASD - Bergerak",
            "SPACE / W / UP - Lompat",
            "ESC - Pause / Kembali",
            "",
            f"High Score: {self.high_score}"
        ]
        
        y_offset = 280
        for instruction in instructions:
            text = font_small.render(instruction, True, WHITE)
            screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, y_offset))
            y_offset += 35
            
        # Gambar Mario kecil
        pygame.draw.rect(screen, RED, (SCREEN_WIDTH // 2 - 20, 500, 40, 50))
        
    def draw_hud(self):
        """Gambar HUD (score, lives, coins)"""
        # Score
        score_text = font_small.render(f"Score: {self.player.score}", True, WHITE)
        screen.blit(score_text, (20, 20))
        
        # Coins
        coin_text = font_small.render(f"Coins: {self.player.coins}", True, YELLOW)
        screen.blit(coin_text, (20, 55))
        
        # Lives
        lives_text = font_small.render(f"Lives: {self.player.lives}", True, RED)
        screen.blit(lives_text, (SCREEN_WIDTH - 120, 20))
        
        # Level
        level_text = font_small.render(f"Level: {self.level}", True, WHITE)
        screen.blit(level_text, (SCREEN_WIDTH // 2 - 40, 20))
        
    def draw_game_over(self):
        """Gambar layar game over"""
        # Overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(180)
        screen.blit(overlay, (0, 0))
        
        # Teks
        game_over = font_large.render("GAME OVER", True, RED)
        screen.blit(game_over, (SCREEN_WIDTH // 2 - game_over.get_width() // 2, 200))
        
        score_text = font_medium.render(f"Final Score: {self.player.score}", True, WHITE)
        screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, 300))
        
        if self.player.score > self.high_score:
            self.high_score = self.player.score
            new_high = font_small.render("New High Score!", True, YELLOW)
            screen.blit(new_high, (SCREEN_WIDTH // 2 - new_high.get_width() // 2, 360))
            
        restart_text = font_small.render("Tekan SPACE untuk main lagi", True, WHITE)
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 420))
        
        menu_text = font_small.render("Tekan ESC untuk ke menu", True, WHITE)
        screen.blit(menu_text, (SCREEN_WIDTH // 2 - menu_text.get_width() // 2, 460))
        
    def draw_pause(self):
        """Gambar layar pause"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(150)
        screen.blit(overlay, (0, 0))
        
        pause_text = font_large.render("PAUSED", True, WHITE)
        screen.blit(pause_text, (SCREEN_WIDTH // 2 - pause_text.get_width() // 2, 250))
        
        continue_text = font_small.render("Tekan SPACE untuk lanjut", True, WHITE)
        screen.blit(continue_text, (SCREEN_WIDTH // 2 - continue_text.get_width() // 2, 350))
        
    def run(self):
        """Main game loop"""
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    
                if event.type == pygame.KEYDOWN:
                    if self.state == "menu":
                        if event.key == pygame.K_SPACE:
                            self.state = "playing"
                            self.create_level()
                            
                    elif self.state == "playing":
                        if event.key == pygame.K_ESCAPE:
                            self.state = "paused"
                            
                    elif self.state == "paused":
                        if event.key == pygame.K_SPACE:
                            self.state = "playing"
                        elif event.key == pygame.K_ESCAPE:
                            self.state = "menu"
                            
                    elif self.state == "game_over":
                        if event.key == pygame.K_SPACE:
                            self.state = "playing"
                            self.create_level()
                        elif event.key == pygame.K_ESCAPE:
                            self.state = "menu"
                            
            # Update game
            if self.state == "playing":
                self.player.update(self.platforms, self.enemies, self.coins, None)
                self.enemies.update()
                self.coins.update()
                
                # Cek game over
                if self.player.lives <= 0:
                    self.state = "game_over"
                    
            # Draw
            screen.fill(SKY_BLUE)
            
            if self.state == "menu":
                self.draw_menu()
            elif self.state in ["playing", "paused", "game_over"]:
                # Gambar awan
                self.clouds.draw(screen)
                
                # Gambar semua sprite
                for sprite in self.all_sprites:
                    # Efek kedip saat invincible
                    if sprite == self.player and self.player.invincible:
                        if self.player.invincible_timer % 10 < 5:
                            screen.blit(sprite.image, sprite.rect)
                    else:
                        screen.blit(sprite.image, sprite.rect)
                        
                self.draw_hud()
                
                if self.state == "paused":
                    self.draw_pause()
                elif self.state == "game_over":
                    self.draw_game_over()
                    
            pygame.display.flip()
            clock.tick(FPS)
            
        pygame.quit()
        sys.exit()


# Jalankan game
if __name__ == "__main__":
    game = Game()
    game.run()
