import pygame 
import sys

pygame.init() 
win_w = 800 
win_h = 600 
window = pygame.display.set_mode((win_w, win_h)) 
pygame.display.set_caption('BABOOY') 

class GameSprite(pygame.sprite.Sprite) : 
    def __init__(self, sprite_img, w, h, x, y, speed_x, speed_y) : 
        pygame.sprite.Sprite.__init__(self)  
        self.w = w
        self.h = h 
        self.image = pygame.transform.scale(pygame.image.load(sprite_img), (self.w, self.h)) 
        self.rect = self.image.get_rect() 
        self.rect_x = x 
        self.rect_y = y 
        self.speed_x = speed_x 
        self.speed_y = speed_y 

    def draw_image(self) : 
        window.blit(self.image, (self.rect_x, self.rect_y)) 

    def update(self) : 
        self.rect_x += self.speed_x 
        self.rect_y += self.speed_y 

ptichka = GameSprite('ptichka.png', 70, 70, 650, 500, 0, 0) 
dog = GameSprite('dog.png', 110, 110, 100, 100, 0, 0) 
wall1 = GameSprite('image.jfif', 20, 220, 400, 0, 0, 0) 
wall2 = GameSprite('image.jfif', 200, 20, 400, 330, 0, 0)
wall3 = GameSprite('image.jfif', 20, 400, 600, 330, 0, 0)
wall4 = GameSprite('image.jfif', 220, 20, 200, 200, 0, 0)
wall5 = GameSprite('image.jfif', 20, 70, 400, 330, 0, 0)
wall6 = GameSprite('image.jfif', 20, 200, 200, 220, 0, 0) 
oreshek = GameSprite('oreshek.png', 50, 50, 100, 500, 0, 0) 

pygame.mixer.init() 
pygame.mixer.music.load('musics.mp3') 
pygame.mixer.music.play(-1) 
pygame.mixer.music.set_volume(0.5) 
lai = pygame.mixer.Sound('lai.ogg') 
lai.set_volume(0.1) 
print(lai.get_volume()) 
Red = (255, 0, 0) 
Orange = (255, 165, 0) 

font_win = pygame.font.SysFont('Georgia', 40) 
dog_win = font_win.render('CAT WIN', True, Red) 
ptichka_win = font_win.render('PTICHKA WIN', True, Orange) 



Aqua = (0, 255, 255)
clock = pygame.time.Clock()  

run = True
finish = False 
while run : 
    for event in pygame.event.get() :
        if event.type == pygame.QUIT : 
            run = False 
        elif event.type == pygame.KEYDOWN : 
            if event.key == pygame.K_w : 
                ptichka.speed_y = -5 
            elif event.key == pygame.K_s : 
                ptichka.speed_y = 5 
            elif event.key == pygame.K_a : 
                ptichka.speed_x = -5 
            elif event.key == pygame.K_d : 
                ptichka.speed_x = 5 
            elif event.key == pygame.K_UP : 
                dog.speed_y = -5 
            elif event.key == pygame.K_DOWN : 
                dog.speed_y = 5 
            elif event.key == pygame.K_LEFT : 
                dog.speed_x = -5 
            elif event.key == pygame.K_RIGHT : 
                dog.speed_x = 5 
        elif event.type == pygame.KEYUP : 
            if event.key == pygame.K_w : 
                ptichka.speed_y = 0 
            elif event.key == pygame.K_s : 
                ptichka.speed_y = 0
            elif event.key == pygame.K_a : 
                ptichka.speed_x = 0
            elif event.key == pygame.K_d : 
                ptichka.speed_x = 0 
            elif event.key == pygame.K_UP : 
                dog.speed_y = 0 
            elif event.key == pygame.K_DOWN : 
                dog.speed_y = 0
            elif event.key == pygame.K_LEFT : 
                dog.speed_x = 0
            elif event.key == pygame.K_RIGHT : 
                dog.speed_x = 0 
        

    if not finish :
        window.fill(Aqua) 
        ptichka.draw_image() 
        dog.draw_image()             
        wall1.draw_image() 
        wall2.draw_image() 
        wall3.draw_image() 
        wall4.draw_image() 
        wall5.draw_image()
        wall6.draw_image()
        ptichka.update()
        dog.update()
        
        if pygame.sprite.collide_rect(ptichka, dog) : 
                lai.play()
                window.blit(dog_win, (400, 300))
                finish = True 
        if pygame.sprite.collide_rect(ptichka, oreshek) : 
                window.blit(ptichka_win, (400, 300))
                finish = True     
    pygame.display.update() 
    clock.tick(47) 