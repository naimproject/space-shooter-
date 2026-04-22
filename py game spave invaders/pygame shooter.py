import pygame
import random
from pygame.locals import *

pygame.init()
W, H = 500, 500
screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()

# Speler
player = [250, 450, 3, 0, 0]  # x, y, levens, score, onzichtbaar

# Lijsten
meteors = []  # [x, y, grootte, hits, kleur]
missiles = []  # [x, y]
last_shot = 0
frame = 0

running = True
while running:
    clock.tick(60)
    
    # Events
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
    
    # Input
    keys = pygame.key.get_pressed()
    if keys[K_LEFT] and player[0] > 0: 
        player[0] -= 5
    if keys[K_RIGHT] and player[0] < W-40: 
        player[0] += 5
    
    # Schieten
    if keys[K_SPACE]:
        now = pygame.time.get_ticks()
        if now - last_shot > 200:
            missiles.append([player[0]+18, player[1]])
            last_shot = now
    
    # Nieuwe meteoriet
    frame += 1
    if frame > 60:
        grootte = random.choice([20, 15, 10, 5])  # Verschillende groottes
        hits = {20:4, 15:3, 10:2, 5:1}[grootte]
        kleur = random.choice([(139,69,19), (128,128,128)])  # Bruin of grijs
        meteors.append([random.randint(20, W-20), 0, grootte, hits, kleur])
        frame = 0
    
    # Updates
    if player[4] > 0: 
        player[4] -= 1  # onzichtbaar teller
    
    # Missiles updaten
    for m in missiles[:]:
        m[1] -= 8
        if m[1] < 0: 
            missiles.remove(m)
    
    # Meteoren updaten
    for m in meteors[:]:
        m[1] += 2
        
        # Check collision met speler (eenvoudige cirkel collision)
        afstand = ((m[0] - (player[0]+20))**2 + (m[1] - (player[1]+20))**2)**0.5
        if afstand < m[2] + 20:  # meteor radius + speler radius
            if player[4] == 0:
                player[2] -= 1
                player[4] = 50
            meteors.remove(m)
            continue
        
        # Check collision met missiles
        for missile in missiles[:]:
            m_afstand = ((m[0] - missile[0])**2 + (m[1] - missile[1])**2)**0.5
            if m_afstand < m[2]:
                m[3] -= 1
                missiles.remove(missile)
                if m[3] <= 0:
                    player[3] += m[2] // 5  # punten gebaseerd op grootte
                    meteors.remove(m)
                break
        
        # Verwijder als buiten beeld
        if m[1] > H: 
            meteors.remove(m)
    
    # Tekenen
    screen.fill((0,0,0))
    
    # Teken speler (driehoek)
    pygame.draw.polygon(screen, (0,255,0), [
        (player[0]+20, player[1]),  # top
        (player[0], player[1]+40),  # linksonder
        (player[0]+40, player[1]+40)  # rechtsonder
    ])
    
    # Schade effect
    if player[4] > 0:
        s = pygame.Surface((40,40))
        s.set_alpha(128)
        s.fill((255,0,0))
        screen.blit(s, (player[0], player[1]))
    
    # Teken meteoren (cirkels)
    for m in meteors:
        pygame.draw.circle(screen, m[4], (m[0], m[1]), m[2])
    
    # Teken missiles (rechthoeken)
    for m in missiles:
        pygame.draw.rect(screen, (255,255,255), (m[0]-2, m[1], 4, 8))
    
    # Score en levens
    font = pygame.font.Font(None, 24)
    screen.blit(font.render(f'Levens: {player[2]}', True, (255,255,255)), (20,10))
    screen.blit(font.render(f'Score: {player[3]}', True, (255,255,255)), (W-120,10))
    
    pygame.display.flip()
    
    # Game over
    if player[2] <= 0:
        screen.fill((0,0,0))
        text = font.render('Druk R voor opnieuw of Q voor stoppen', True, (255,0,0))
        screen.blit(text, (50, H//2))
        pygame.display.flip()
        
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == QUIT: 
                    running = False
                    waiting = False
                if event.type == KEYDOWN:
                    if event.key == K_r: 
                        player = [250,450,3,0,0]
                        meteors = []
                        missiles = []
                        waiting = False
                    if event.key == K_q: 
                        running = False
                        waiting = False

pygame.quit()