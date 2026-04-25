import random
import pygame
import time
import sys

pygame.init()
screen = pygame.display.set_mode((1200, 750))
pygame.display.set_caption('可视化1')


x = 120
n = 10
w = 1
w2 = 1
a = []
f_ = 0
m = (450 / x)
colork = []

for i in range(x):
     a.append(i + 1)
     colork.append('white')
random.shuffle(a)

screen.fill('black')
for i in range(x):
    pygame.draw.rect(screen, colork[i], (i * n + w, 750 - (a[i] * m), n - w2, a[i] * m), width=0)
pygame.display.flip()


time.sleep(3)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
            pygame.quit()
    if f_ == 0:
        maxn = 0
        for i in range(x):
            if a[i] < maxn:
                colork[i] = '#333333'
            else:
                maxn = a[i]
            screen.fill('black')
            for i1 in range(x):
                if i1 == i:
                    pygame.draw.rect(screen, 'red', (i1 * n + w, 750 - (a[i1] * m), n - w2, a[i1] * m), width=0)
                else:
                    pygame.draw.rect(screen, colork[i1], (i1 * n + w, 750 - (a[i1] * m), n - w2, a[i1] * m), width=0)
            pygame.display.flip()
            time.sleep(0.05)
        f_ = 1
    else:
        screen.fill('black')
        for i in range(x):
            pygame.draw.rect(screen, colork[i], (i * n + w, 750 - (a[i] * m), n - w2, a[i] * m), width=0)
        pygame.display.flip()