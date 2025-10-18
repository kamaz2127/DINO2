# підключення pygame
import pygame
from random import randint
import os

# кольори
YELLOW = (200, 200, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)


FPS = 50


# налаштування Pygame
pygame.init()
screen = pygame.display.set_mode((500, 500))



# шлях до папки з картинками
IMAGE_PATH = r"D:\Python\DINO\image"

image_player_run1 = pygame.image.load(os.path.join(IMAGE_PATH, "DinoRun1.png")).convert_alpha()
image_player_run2 = pygame.image.load(os.path.join(IMAGE_PATH, "DinoRun2.png")).convert_alpha()
image_player_jump = pygame.image.load(os.path.join(IMAGE_PATH, "DinoJump.png")).convert_alpha()

image_cactus = pygame.image.load(os.path.join(IMAGE_PATH, "SmallCactus1.png"))
image_cloud = pygame.image.load(os.path.join(IMAGE_PATH, "Cloud.png"))
image_ground = pygame.image.load(os.path.join(IMAGE_PATH, "Track.png"))




# текстова позначка
class Label:
    def __init__(self, x, y, size, color="black", default_text="text"):
        self.font = pygame.font.Font(None, size)
        self.coord = (x, y)
        self.color = color
        self.set_text(default_text)


    def set_text(self, text):
        self.image = self.font.render(text, True, self.color)


    def draw(self, screen):
        screen.blit(self.image, self.coord)




class Button():
    # з попереднього проєкту
    def __init__(self, x, y, text, w):
        self.rect = pygame.Rect(x, y, w, 50)
        self.rect_image = pygame.Surface((w, 50))
        self.rect_image.fill(BLUE)
        self.rect_image_active = pygame.Surface((w, 50))
        self.rect_image_active.fill(GREEN)
        self.font = pygame.font.Font(None, 32)
        self.text_image = self.font.render(text, True, RED)
        self.text_rect = self.text_image.get_rect()
        self.text_rect.x = self.rect.x + 20
        self.text_rect.y = y+5
        self.active = False
        self.fn = None


    def update(self):
        x, y = pygame.mouse.get_pos()
        collision = self.rect.collidepoint(x, y)
        if collision:
            self.active = True
            click = pygame.mouse.get_pressed()[0]
            if click and self.fn:
                self.fn()
        else:
            self.active = False


    def draw(self, surface):
        if self.active:
            surface.blit(self.rect_image, (self.rect.x, self.rect.y))
        else:
            surface.blit(self.rect_image_active, (self.rect.x, self.rect.y))
        surface.blit(self.text_image, (self.text_rect.x, self.text_rect.y))


    def onclick(self, fn):
        self.fn = fn


# гравець, вбудоване керування




class Player:
    def __init__(self, x, y, images):
        self.images = images
        self.image = image_player_run1


        self.animation_count = 0
        self.current_image = 0


        self.max_y = y
        self.rect = pygame.Rect(
            x, y, self.image.get_width(), self.image.get_height())
        self.velocity = 0
        self.GRAVITY = 0.7
        self.in_air = False


    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.left -= 5
        elif keys[pygame.K_RIGHT]:
            self.rect.left += 5


        if keys[pygame.K_SPACE] and not self.in_air:
            self.velocity = 15
            self.in_air = True
            self.animation_count = 0
            self.current_image = 0
            self.image = self.images[2]


        if self.in_air:
            self.rect.top -= self.velocity
            self.velocity -= self.GRAVITY
            if self.rect.top >= self.max_y:
                self.in_air = False
                self.rect.top = self.max_y
        else:
            self.animation_count += 1
            if self.animation_count >= 15:
                self.animation_count = 0
                self.current_image += 1
                if self.current_image > 1:
                    self.current_image = 0
                self.image = self.images[self.current_image]


    def draw(self, screen):
        screen.blit(self.image, (self.rect.left, self.rect.top))
        # pygame.draw.rect(screen, RED, self.rect, 2)




# кактус, що рухається ліворуч
class Cactus:
    def __init__(self, x, y):
        super().__init__()
        self.image = image_cactus
        self.rect = pygame.Rect(
            x, y, self.image.get_width(), self.image.get_height())


    def update(self):
        self.rect.left -= 2


    def draw(self, screen):
        screen.blit(self.image, (self.rect.left, self.rect.top))
        # pygame.draw.rect(screen, RED, self.rect, 2)




# клас хмари, яка рухається ліворуч
class Cloud:
    def __init__(self):
        super().__init__()
        self.image = image_cloud
        self.rect = pygame.Rect(500, randint(
            20, 300), self.image.get_width(), self.image.get_height())


    def update(self):
        self.rect.left -= 2


    def draw(self, screen):
        screen.blit(self.image, (self.rect.left, self.rect.top))




#  трек та хмари, все що не взаємодіє з гравцем (візуальні ефекти)
class Enviroment:
    def __init__(self, x, y):
        super().__init__()
        self.image = image_ground
        self.rect = pygame.Rect(
            x, y, self.image.get_width(), self.image.get_height())
        self.ground_count = 0
        self.clouds = []
        self.cloud_count = 0
        self.cloud_count_max = 100


    def update(self):
        self.rect.left -= 2
        self.ground_count += 1
        if self.ground_count == 800:
            self.ground_count = 0
            self.rect.left = 0


        self.cloud_count += 1
        if self.cloud_count == self.cloud_count_max:
            self.cloud_count = 0
            self.cloud_count_max = randint(80, 200)
            self.clouds.append(Cloud())


        for c in self.clouds:
            c.update()
            if c.rect.right < 0:
                self.clouds.remove(c)


    def draw(self, screen):
        screen.blit(self.image, (self.rect.left, self.rect.top))
        for c in self.clouds:
            c.draw(screen)




#  кактуси, обробка руху та видалення, ще є котроль статистики
class CactusGroup:
    def __init__(self, label):
        self.label = label
        self.count = 0
        self.count_max = 0
        self.obstacles = []
        self.score = 0


    def update(self):
        if self.count == 0:
            self.count_max = randint(150, 250)
        self.count += 1


        if self.count == self.count_max:
            self.count = 0
            self.obstacles.append(Cactus(500, 400))


        for o in self.obstacles:
            o.update()
            if o.rect.right < 0:
                self.obstacles.remove(o)
                self.score += 100
                self.label.set_text(f"Score: {self.score}")


    def draw(self, screen):
        for o in self.obstacles:
            o.draw(screen)




##################################
# ігрові об'єкти та ігровий цикл
def game(ongameover, onvictory):
    label = Label(300, 20, 28, BLACK, f"Score: {0}")
    cactus_group = CactusGroup(label)
    player = Player(100, 380, (image_player_run1,
                    image_player_run2, image_player_jump))
    enviroment = Enviroment(0, 460)


    # створення годинника
    clock = pygame.time.Clock()
    running = True


    while running:
        # обробка подій
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()


        # заливка екрана кольором, відображення прямокутників
        screen.fill(WHITE)
        player.update()
        enviroment.update()
        cactus_group.update()


        for cactus in cactus_group.obstacles:
            if cactus.rect.colliderect(player.rect):
                ongameover()
                return


        if (cactus_group.score >= 1000):
            onvictory()
            return


        enviroment.draw(screen)
        cactus_group.draw(screen)
        label.draw(screen)
        player.draw(screen)


        # оновлення дисплея та обмеження частоти
        pygame.display.flip()
        clock.tick(FPS)




def menu():
    global running
    start_button = Button(100, 200, "Почати гру", 300)


    def on_start():
        global game_part
        game_part = "game"


    start_button.onclick(on_start)


    while game_part == "menu":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        start_button.update()
        screen.fill(WHITE)
        start_button.draw(screen)
        # оновлення дисплея
        pygame.display.flip()
        clock.tick(50)




def game_function():
    def ongameover():
        global game_part
        game_part = "gameover"


    def onvictory():
        global game_part
        game_part = "victory"


    game(ongameover, onvictory)




def victory():
    global game_part
    font = pygame.font.Font(None, 48)
    img = font.render("Перемога", True, WHITE)
    menu_button = Button(100, 300, "Меню", 300)


    def on_menu():
        global game_part
        game_part = "menu"


    menu_button.onclick(on_menu)


    while game_part == "victory":
        menu_button.update()
        screen.fill(GREEN)
        screen.blit(img, (150, 100))
        menu_button.draw(screen)
        # оновлення дисплея
        pygame.display.flip()


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        clock.tick(50)




def gameover():
    global game_part
    font = pygame.font.Font(None, 48)
    img = font.render("Програш", True, WHITE)
    menu_button = Button(100, 300, "Меню", 300)


    def on_menu():
        global game_part
        game_part = "menu"


    menu_button.onclick(on_menu)


    while game_part == "gameover":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        menu_button.update()
        screen.fill(RED)
        screen.blit(img, (150, 100))
        menu_button.draw(screen)
        # оновлення дисплея
        pygame.display.flip()
        clock.tick(50)




game_part = "menu"


clock = pygame.time.Clock()
running = True


# цикл з вибором меню
while running:
    if game_part == "menu":
        menu()
    elif game_part == "game":
        game_function()
    elif game_part == "victory":
        victory()
    elif game_part == "gameover":
        gameover()




pygame.quit()






