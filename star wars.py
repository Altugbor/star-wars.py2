import pygame

pygame.init()
pygame.font.init()
pygame.mixer.init()

WIDTH,HEIGHT = 900,500
screen = pygame.display.set_mode((WIDTH,HEIGHT))
background=pygame.image.load("images/sky2.png")
yellowship=pygame.image.load("images/yellow.png")
yellowship=pygame.transform.scale(yellowship,(50,50))
yellowship=pygame.transform.rotate(yellowship,90)
yellow=pygame.Rect(225,250,10,10)
redship=pygame.image.load("images/red.png")
redship=pygame.transform.scale(redship,(50,50))
redship=pygame.transform.rotate(redship,270)
red=pygame.Rect(725,250,10,10)
boarder=pygame.Rect(450,0,20,500)
clock = pygame.time.Clock()
red_bullets = []
yellow_bullets = []
def red_handle_movement(keys_pressed,red):
    if keys_pressed[pygame.K_UP]:
        red.y-=5
    if keys_pressed[pygame.K_DOWN]:
        red.y+=5
    if keys_pressed[pygame.K_LEFT] and red.x>450:
        red.x-=5
    if keys_pressed[pygame.K_RIGHT]:
        red.x+=5
def yellow_handle_movement(keys_pressed,yellow):
    if keys_pressed[pygame.K_w]:
        yellow.y-=5
    if keys_pressed[pygame.K_s]:
        yellow.y+=5
    if keys_pressed[pygame.K_a]:
        yellow.x-=5
    if keys_pressed[pygame.K_d] and yellow.x<440:
        yellow.x+=5
while(True):
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                bullet=pygame.Rect(yellow.x,yellow.y,20,5)
                yellow_bullets.append(bullet)
            if event.key == pygame.K_SPACE:
                bullet=pygame.Rect(red.x,red.y+25,20,5)
                red_bullets.append(bullet)
    screen.blit(background,(0,0)) 
    pygame.draw.rect(screen,"black",boarder)
    screen.blit(yellowship,(yellow.x,yellow.y))
    screen.blit(redship,(red.x,red.y))
    keys_pressed = pygame.key.get_pressed()
    red_handle_movement(keys_pressed,red)
    yellow_handle_movement(keys_pressed,yellow)
    for bullet in red_bullets:
        pygame.draw.rect(screen,"red",bullet)
    pygame.display.update()       