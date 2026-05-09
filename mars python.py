
import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 1200, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("неудачная посадка")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (150, 50, 50)
GROUND_COLOR = (120, 60, 60)
GREEN = (50, 200, 50)
GRAY = (100, 100, 100)
BLUE = (80, 150, 255)
PURPLE = (180, 80, 255)
YELLOW = (255, 220, 80)

GROUND_Y = HEIGHT - 120

font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 28)

game_state = "menu"

button_rect = pygame.Rect(500, 300, 220, 90)

astronaut_frames = [
    pygame.transform.scale(pygame.image.load("New Piskel (9).png"), (100, 100)),
    pygame.transform.scale(pygame.image.load("New Piskel (10).png"), (100, 100))
]

frame_index = 0
animation_timer = 0
animation_speed = 150

facing_right = True

rock = pygame.transform.scale(pygame.image.load("New Piskel (7).png"), (60, 60))

base = pygame.transform.scale(pygame.image.load("New Piskel (6).png"), (170, 170))
base_upgraded = pygame.transform.scale(pygame.image.load("New Piskel (8).png"), (170, 170))

pickaxe = pygame.image.load("New Piskel (14).png")
pickaxe = pygame.transform.scale(pickaxe, (60, 40))

soil_img = pygame.transform.scale(
    pygame.image.load("New Piskel (11).png"), (80, 60))

mirinium_img = pygame.transform.scale(
    pygame.image.load("New Piskel (13).png"), (80, 80))

seed_img = pygame.transform.scale(
    pygame.image.load("New Piskel (12).png"), (80, 80))

farm_img = pygame.transform.scale(
    pygame.image.load("New Piskel (15).png"), (220, 220))

player_x = 200
player_y = GROUND_Y - 100
speed = 5

vel_y = 0
gravity = 0.5
jump_power = -12
on_ground = True

rock_x = 20
rock_y = GROUND_Y - 60
rock_taken = False
rock_timer = 0
collecting = False

base_x = WIDTH - 260
base_y = GROUND_Y - 170
base_built = False

resources_spawned = False

soil_x = 250
soil_y = GROUND_Y - 60
soil_amount = 0

mirinium_x = 550
mirinium_y = GROUND_Y - 80
mirinium_amount = 0

seed_x = 850
seed_y = GROUND_Y - 80
seed_amount = 0

soil_exists = True
mirinium_exists = True
seed_exists = True

farm_unlocked = False
farm_button_rect = pygame.Rect(430, 300, 340, 80)

mining_timer = 0
current_resource = None

running = True

while running:

    screen.fill(RED)

    dt = clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if game_state == "menu":

                if button_rect.collidepoint(event.pos):
                    game_state = "game"

            if farm_button_rect.collidepoint(event.pos):

                if soil_amount >= 200 and mirinium_amount >= 200 and seed_amount >= 200:
                    farm_unlocked = True

        if event.type == pygame.KEYDOWN:

            if game_state == "game":

                if (event.key == pygame.K_UP or event.key == pygame.K_SPACE) and on_ground:
                    vel_y = jump_power
                    on_ground = False

    keys = pygame.key.get_pressed()

    if game_state == "menu":

        pygame.draw.rect(screen, (100, 30, 30), button_rect)

        text = font.render("START", True, WHITE)

        screen.blit(text, (button_rect.x + 55, button_rect.y + 28))

    elif game_state == "game":

        moving = False

        if keys[pygame.K_LEFT]:
            player_x -= speed
            moving = True
            facing_right = False

        if keys[pygame.K_RIGHT]:
            player_x += speed
            moving = True
            facing_right = True

        player_x = max(0, min(player_x, WIDTH - 100))

        if moving:

            animation_timer += dt

            if animation_timer >= animation_speed:
                frame_index = (frame_index + 1) % 2
                animation_timer = 0

        else:
            frame_index = 0

        vel_y += gravity
        player_y += vel_y

        if player_y + 100 >= GROUND_Y:

            player_y = GROUND_Y - 100
            vel_y = 0
            on_ground = True

        pygame.draw.rect(
            screen,
            GROUND_COLOR,
            (0, GROUND_Y, WIDTH, HEIGHT - GROUND_Y)
        )

        player_rect = pygame.Rect(player_x, player_y, 100, 100)

        if not rock_taken and not base_built:

            rock_rect = pygame.Rect(rock_x, rock_y, 60, 60)

            screen.blit(rock, (rock_x, rock_y))

            if player_rect.colliderect(rock_rect):

                collecting = True
                rock_timer += dt

            else:

                collecting = False
                rock_timer = 0

            if collecting:

                progress = min(rock_timer / 3000, 1)

                pygame.draw.rect(
                    screen,
                    GRAY,
                    (player_x + 10, player_y - 20, 80, 10)
                )

                pygame.draw.rect(
                    screen,
                    GREEN,
                    (player_x + 10, player_y - 20,
                     int(80 * progress), 10)
                )

            if rock_timer >= 3000:

                rock_taken = True
                collecting = False
                rock_timer = 0

        if rock_taken and not base_built:
            screen.blit(rock, (player_x + 20, player_y + 30))

        base_rect = pygame.Rect(base_x, base_y, 170, 170)

        if not base_built:
            screen.blit(base, (base_x, base_y))
        else:
            screen.blit(base_upgraded, (base_x, base_y))

        if player_rect.colliderect(base_rect) and rock_taken:

            base_built = True
            rock_taken = False
            resources_spawned = True


        if resources_spawned:

            soil_rect = pygame.Rect(soil_x, soil_y, 60, 60)
            mirinium_rect = pygame.Rect(mirinium_x, mirinium_y, 60, 60)
            seed_rect = pygame.Rect(seed_x, seed_y, 60, 60)

            if soil_exists:
                screen.blit(soil_img, (soil_x, soil_y))

            if mirinium_exists:
                screen.blit(mirinium_img, (mirinium_x, mirinium_y))

            if seed_exists:
                screen.blit(seed_img, (seed_x, seed_y))

            current_resource = None

            if soil_exists and player_rect.colliderect(soil_rect):
                current_resource = "soil"

            if mirinium_exists and player_rect.colliderect(mirinium_rect):
                current_resource = "mirinium"

            if seed_exists and player_rect.colliderect(seed_rect):
                current_resource = "seed"

            if current_resource is not None:

                mining_timer += dt

                progress = min(mining_timer / 2000, 1)

                pygame.draw.rect(
                    screen,
                    GRAY,
                    (player_x + 10, player_y - 20, 100, 12)
                )

                pygame.draw.rect(
                    screen,
                    GREEN,
                    (player_x + 10, player_y - 20,
                     int(100 * progress), 12)
                )

                if mining_timer >= 2000:

                    if current_resource == "soil":

                        soil_amount = min(200, soil_amount + 50)

                        if soil_amount >= 200:
                            soil_exists = False

                    elif current_resource == "mirinium":

                        mirinium_amount = min(200, mirinium_amount + 50)

                        if mirinium_amount >= 200:
                            mirinium_exists = False

                    elif current_resource == "seed":

                        seed_amount = min(200, seed_amount + 50)

                        if seed_amount >= 200:
                            seed_exists = False

                    mining_timer = 0
                    current_resource = None

            else:
                mining_timer = 0


        pygame.draw.rect(screen, GRAY, (20, 20, 200, 20))
        pygame.draw.rect(
            screen,
            YELLOW,
            (20, 20, min(soil_amount, 200), 20)
        )

        soil_text = small_font.render(
            f"инопланетная почва: {soil_amount}",
            True,
            WHITE
        )

        screen.blit(soil_text, (20, 45))

        pygame.draw.rect(screen, GRAY, (250, 20, 200, 20))
        pygame.draw.rect(
            screen,
            BLUE,
            (250, 20, min(mirinium_amount, 200), 20)
        )

        mir_text = small_font.render(
            f"мириниум: {mirinium_amount}",
            True,
            WHITE
        )

        screen.blit(mir_text, (250, 45))

        pygame.draw.rect(screen, GRAY, (480, 20, 200, 20))
        pygame.draw.rect(
            screen,
            GREEN,
            (480, 20, min(seed_amount, 200), 20)
        )

        seed_text = small_font.render(
            f"инопланетные семечки: {seed_amount}",
            True,
            WHITE
        )

        screen.blit(seed_text, (480, 45))

        if soil_amount >= 200 and mirinium_amount >= 200 and seed_amount >= 200 and not farm_unlocked:

            pygame.draw.rect(screen, PURPLE, farm_button_rect)

            farm_text = font.render(
                "создайте ферму!",
                True,
                WHITE
            )

            screen.blit(
                farm_text,
                (farm_button_rect.x + 35,
                 farm_button_rect.y + 25)
            )

        if farm_unlocked:
            screen.blit(
                farm_img,
                (20, GROUND_Y - 220)
            )

            pygame.draw.rect(
                screen,
                YELLOW,
                (220, 230, 760, 120)
            )

            victory_text = font.render(
                "Вы доказали что на Марсе могут расти огурцы!",
                True,
                BLACK
            )

            text_rect = victory_text.get_rect(center=(600, 290))

            screen.blit(
                victory_text,
                text_rect
            )

        current_frame = astronaut_frames[frame_index]

        if facing_right:

            screen.blit(
                current_frame,
                (player_x, player_y)
            )

        else:

            flipped = pygame.transform.flip(
                current_frame,
                True,
                False
            )

            screen.blit(
                flipped,
                (player_x, player_y)
            )

        if resources_spawned:

            if facing_right:

                screen.blit(
                    pickaxe,
                    (player_x + 60, player_y + 35)
                )

            else:

                flipped_pickaxe = pygame.transform.flip(
                    pickaxe,
                    True,
                    False
                )

                screen.blit(
                    flipped_pickaxe,
                    (player_x, player_y + 35)
                )

    pygame.display.update()

pygame.quit()
sys.exit()