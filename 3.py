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
co = ['orange','blue','green','yellow','grey','pink','brown','purple','#6350AE', '#32C518', '#39EC1A', '#D85ECA', '#71B4EF', '#BFDE16', '#0729DB', '#B693A0', '#34B5AC', '#1CD258', '#3759F4', '#657A92', '#E8F261', '#B81DE0', '#A7FB93', '#8E1CB6', '#7FBA02', '#D315B2', '#6B14C0', '#61DE97', '#810DA4', '#74C519', '#FD4E58', '#D1BC03', '#570814', '#E80642', '#379805', '#7C58E4', '#85049A', '#96F4ED', '#2AF318', '#FD98B5', '#01AC9B', '#4BAF28', '#8204B6', '#A7BF03', '#1F4D03', '#09FDC7', '#1F273C', '#19D03B', '#B4E937', '#05D648', '#09F265', '#EB2A9C', '#37E0F1', '#A0B274', '#680A37', '#A9FC60', '#E9AF25', '#641CA5', '#1368CB', '#24BC63', '#AC76F1', '#9D0E2B', '#5C9016', '#D4E658', '#7319F8', '#12AD65', '#7DCB49', '#DF8763']
c1 = 0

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
            if a[i] > maxn:
                colork[i] = co[c1]
                maxn = a[i]
            else:
                maxn = a[i]
                c1 += 1
                colork[i] = co[c1]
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