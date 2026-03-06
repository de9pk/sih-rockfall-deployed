import pygame
import math

pygame.init()
win = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Polygon Rotation - Static")

# Square points
x = [200, 250, 250, 200]
y = [200, 200, 250, 250]

# Rotation angle
angle = 45
rad = math.radians(angle)

# Pivot
xc, yc = 225, 225

# Rotated points
xr = []
yr = []
for i in range(4):
    xr_i = xc + (x[i]-xc)*math.cos(rad) - (y[i]-yc)*math.sin(rad)
    yr_i = yc + (x[i]-xc)*math.sin(rad) + (y[i]-yc)*math.cos(rad)
    xr.append(xr_i)
    yr.append(yr_i)

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    win.fill((255, 255, 255))

    # Original polygon
    pygame.draw.polygon(win, (255,0,0), list(zip(x, y)), 2)

    # Rotated polygon
    pygame.draw.polygon(win, (0,255,0), list(zip(xr, yr)), 2)

    pygame.display.update()

pygame.quit()