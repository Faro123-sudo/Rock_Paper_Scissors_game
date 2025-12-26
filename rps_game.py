"""
Rock Paper Scissors Battle Simulation

A dynamic simulation game where Rock, Paper, and Scissors entities move around
a grid, collide, and convert based on classic game rules. Players control one
entity while AI entities interact autonomously.

Features:
- Real-time entity movement and collision detection
- Conversion mechanics: Rock beats Scissors, Scissors beats Paper, Paper beats Rock
- Live population counters
- Player-controlled entity with keyboard input
- Menu system and game over screens

Controls:
- Menu: Click emoji buttons to choose weapon
- Gameplay: WASD or arrow keys to move
- Game Over: Click Play Again or Quit

Author: Beno  Limaro Stephanie
License: MIT
"""

import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60
ENTITY_SIZE = 30
SPEED = 2

# Colors
BACKGROUND = (240, 240, 240)
TEXT_COLOR = (0, 0, 0)
BUTTON_COLOR = (100, 150, 255)
BUTTON_HOVER = (150, 200, 255)
PLAYER_HIGHLIGHT = (255, 215, 0)
WIN_COLOR = (50, 200, 50)
LOSE_COLOR = (255, 50, 50)

# Game elements
ROCK = 0
PAPER = 1
SCISSORS = 2

EMOJIS = ['🪨', '📄', '✂️']
NAMES = ['Rock', 'Paper', 'Scissors']

class Entity:
    def __init__(self, x, y, entity_type, is_player=False):
        self.x = x
        self.y = y
        self.type = entity_type
        self.is_player = is_player
        self.dx = random.choice([-SPEED, SPEED])
        self.dy = random.choice([-SPEED, SPEED])
        self.alive = True

    def move(self):
        if not self.is_player:
            self.x += self.dx
            self.y += self.dy
            # Bounce off walls
            if self.x <= 0 or self.x >= WIDTH - ENTITY_SIZE:
                self.dx = -self.dx
            if self.y <= 80 or self.y >= HEIGHT - ENTITY_SIZE:
                self.dy = -self.dy

    def draw(self, screen, font):
        if self.alive:
            text = font.render(EMOJIS[self.type], True, TEXT_COLOR)
            # Highlight player entity
            if self.is_player:
                pygame.draw.circle(screen, PLAYER_HIGHLIGHT, 
                                 (int(self.x + ENTITY_SIZE/2), int(self.y + ENTITY_SIZE/2)), 
                                 ENTITY_SIZE, 3)
            screen.blit(text, (int(self.x), int(self.y)))

class Button:
    def __init__(self, x, y, width, height, text, value):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.value = value
        self.hovered = False

    def draw(self, screen, font):
        color = BUTTON_HOVER if self.hovered else BUTTON_COLOR
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, TEXT_COLOR, self.rect, 3, border_radius=10)
        
        text_surface = font.render(self.text, True, TEXT_COLOR)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.hovered:
                return self.value
        return None

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Rock Paper Scissors Battle")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)
        self.emoji_font = pygame.font.SysFont('Segoe UI Emoji', 40)
        
        self.state = "MENU"  # MENU, PLAYING, GAME_OVER
        self.player_choice = None
        self.entities = []
        self.player_entity = None
        self.winner = None
        
        # Create menu buttons
        self.menu_buttons = [
            Button(200, 200, 150, 100, EMOJIS[ROCK], ROCK),
            Button(400, 200, 150, 100, EMOJIS[PAPER], PAPER),
            Button(600, 200, 150, 100, EMOJIS[SCISSORS], SCISSORS)
        ]
        
        self.play_again_button = Button(300, 400, 200, 60, "Play Again", "PLAY_AGAIN")
        self.quit_button = Button(300, 480, 200, 60, "Quit", "QUIT")

    def spawn_entities(self, player_type):
        self.entities = []
        
        # Spawn player entity in center
        self.player_entity = Entity(WIDTH/2 - ENTITY_SIZE/2, HEIGHT/2 - ENTITY_SIZE/2, 
                                    player_type, is_player=True)
        self.entities.append(self.player_entity)
        
        # Spawn AI entities (5 of each type except player's choice gets only 3)
        for entity_type in [ROCK, PAPER, SCISSORS]:
            count = 3 if entity_type == player_type else 5
            for _ in range(count):
                x = random.randint(0, WIDTH - ENTITY_SIZE)
                y = random.randint(80, HEIGHT - ENTITY_SIZE)
                # Don't spawn too close to player
                while abs(x - WIDTH/2) < 100 and abs(y - HEIGHT/2) < 100:
                    x = random.randint(0, WIDTH - ENTITY_SIZE)
                    y = random.randint(80, HEIGHT - ENTITY_SIZE)
                self.entities.append(Entity(x, y, entity_type))

    def move_player(self, keys):
        if self.player_entity and self.player_entity.alive:
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.player_entity.x = max(0, self.player_entity.x - SPEED * 2)
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.player_entity.x = min(WIDTH - ENTITY_SIZE, self.player_entity.x + SPEED * 2)
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                self.player_entity.y = max(80, self.player_entity.y - SPEED * 2)
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.player_entity.y = min(HEIGHT - ENTITY_SIZE, self.player_entity.y + SPEED * 2)

    def update(self):
        for entity in self.entities:
            if entity.alive:
                entity.move()

        # Check collisions
        to_convert = []
        for i in range(len(self.entities)):
            if not self.entities[i].alive:
                continue
            for j in range(i + 1, len(self.entities)):
                if not self.entities[j].alive:
                    continue
                    
                e1 = self.entities[i]
                e2 = self.entities[j]
                dist = ((e1.x - e2.x)**2 + (e1.y - e2.y)**2)**0.5
                
                if dist < ENTITY_SIZE * 1.5:
                    # Determine winner
                    if (e1.type == ROCK and e2.type == SCISSORS) or \
                       (e1.type == SCISSORS and e2.type == PAPER) or \
                       (e1.type == PAPER and e2.type == ROCK):
                        to_convert.append((j, e1.type))
                    elif (e2.type == ROCK and e1.type == SCISSORS) or \
                         (e2.type == SCISSORS and e1.type == PAPER) or \
                         (e2.type == PAPER and e1.type == ROCK):
                        to_convert.append((i, e2.type))

        # Apply conversions
        for idx, new_type in to_convert:
            entity = self.entities[idx]
            if entity.is_player:
                entity.alive = False
                self.check_game_over()
            else:
                entity.type = new_type

        # Check if only one type remains
        self.check_game_over()

    def check_game_over(self):
        alive_types = set()
        for entity in self.entities:
            if entity.alive:
                alive_types.add(entity.type)
        
        if len(alive_types) == 1:
            winning_type = list(alive_types)[0]
            if self.player_entity.alive and winning_type == self.player_entity.type:
                self.winner = "WIN"
            else:
                self.winner = "LOSE"
            self.state = "GAME_OVER"
        elif not self.player_entity.alive:
            self.winner = "LOSE"
            self.state = "GAME_OVER"

    def draw_menu(self):
        self.screen.fill(BACKGROUND)
        
        # Title
        title = self.large_font.render("Rock Paper Scissors", True, TEXT_COLOR)
        title_rect = title.get_rect(center=(WIDTH/2, 100))
        self.screen.blit(title, title_rect)
        
        # Instructions
        inst = self.font.render("Choose your weapon:", True, TEXT_COLOR)
        inst_rect = inst.get_rect(center=(WIDTH/2, 160))
        self.screen.blit(inst, inst_rect)
        
        # Draw buttons
        for button in self.menu_buttons:
            button.draw(self.screen, self.emoji_font)
        
        # Labels under buttons
        labels = ["Rock", "Paper", "Scissors"]
        for i, label in enumerate(labels):
            text = self.font.render(label, True, TEXT_COLOR)
            text_rect = text.get_rect(center=(275 + i * 200, 320))
            self.screen.blit(text, text_rect)
        
        pygame.display.flip()

    def draw_game(self):
        self.screen.fill(BACKGROUND)
        
        # Draw entities
        for entity in self.entities:
            entity.draw(self.screen, self.emoji_font)
        
        # Draw counters
        rock_count = sum(1 for e in self.entities if e.alive and e.type == ROCK)
        paper_count = sum(1 for e in self.entities if e.alive and e.type == PAPER)
        scissors_count = sum(1 for e in self.entities if e.alive and e.type == SCISSORS)
        
        counter_text = f"🪨: {rock_count}  📄: {paper_count}  ✂️: {scissors_count}"
        text = self.font.render(counter_text, True, TEXT_COLOR)
        self.screen.blit(text, (10, 10))
        
        # Instructions
        inst = self.font.render("Use WASD or Arrow Keys to move", True, TEXT_COLOR)
        self.screen.blit(inst, (10, 50))
        
        pygame.display.flip()

    def draw_game_over(self):
        self.screen.fill(BACKGROUND)
        
        # Result
        if self.winner == "WIN":
            result_text = "YOU WIN!"
            color = WIN_COLOR
        else:
            result_text = "YOU LOSE!"
            color = LOSE_COLOR
        
        result = self.large_font.render(result_text, True, color)
        result_rect = result.get_rect(center=(WIDTH/2, 150))
        self.screen.blit(result, result_rect)
        
        # Show player choice
        choice_text = f"You played: {EMOJIS[self.player_choice]} {NAMES[self.player_choice]}"
        choice = self.font.render(choice_text, True, TEXT_COLOR)
        choice_rect = choice.get_rect(center=(WIDTH/2, 250))
        self.screen.blit(choice, choice_rect)
        
        # Draw buttons
        self.play_again_button.draw(self.screen, self.font)
        self.quit_button.draw(self.screen, self.font)
        
        pygame.display.flip()

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if self.state == "MENU":
                    for button in self.menu_buttons:
                        choice = button.handle_event(event)
                        if choice is not None:
                            self.player_choice = choice
                            self.spawn_entities(choice)
                            self.state = "PLAYING"
                            self.winner = None
                
                elif self.state == "GAME_OVER":
                    action = self.play_again_button.handle_event(event)
                    if action == "PLAY_AGAIN":
                        self.state = "MENU"
                    
                    action = self.quit_button.handle_event(event)
                    if action == "QUIT":
                        running = False

            if self.state == "MENU":
                self.draw_menu()
            
            elif self.state == "PLAYING":
                keys = pygame.key.get_pressed()
                self.move_player(keys)
                self.update()
                self.draw_game()
            
            elif self.state == "GAME_OVER":
                self.draw_game_over()
            
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
