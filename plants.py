import pygame
import math
import sys

# הגדרות חלון
WIDTH, HEIGHT = 1000, 1000
CENTER = (WIDTH // 2, HEIGHT // 2)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("מערכת השמש - עם מרחק ומהירות")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 16)

# צבעים
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
GRAY = (200, 200, 200)
ORANGE = (255, 160, 50)
BLUE = (100, 150, 255)
RED = (255, 100, 100)
BROWN = (180, 120, 50)
LIGHT_YELLOW = (255, 255, 180)
CYAN = (150, 255, 255)
LIGHT_BLUE = (180, 180, 255)

# הגדרת כוכבי הלכת: (שם, צבע, רדיוס מסלול בפיקסלים, גודל בפיקסלים, מהירות זוויתית)
planets = [
    ("Mercury", GRAY,  60,  4, 0.045),
    ("Venus",   ORANGE,100,  6, 0.035),
    ("Earth",   BLUE,  140,  7, 0.025),
    ("Mars",    RED,   180,  5, 0.02),
    ("Jupiter", BROWN, 250, 10, 0.012),
    ("Saturn",  LIGHT_YELLOW, 320, 9, 0.010),
    ("Uranus",  CYAN,  390, 8, 0.008),
    ("Neptune", LIGHT_BLUE, 450, 8, 0.006),
]

angles = [0 for _ in planets]

# קנה מידה: 1 פיקסל = 10^6 ק"מ (סימון בלבד)
PIXEL_TO_KM = 1e6

running = True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)

    # שמש
    pygame.draw.circle(screen, YELLOW, CENTER, 25)

    # מסלולים
    for name, color, orbit_radius, size, speed in planets:
        pygame.draw.circle(screen, (60, 60, 60), CENTER, orbit_radius, 1)

    # עדכון מיקום כוכבי לכת וציור
    for i, (name, color, orbit_radius, size, speed) in enumerate(planets):
        angles[i] += speed
        x = CENTER[0] + orbit_radius * math.cos(angles[i])
        y = CENTER[1] + orbit_radius * math.sin(angles[i])

        pygame.draw.circle(screen, color, (int(x), int(y)), size)

        # המרחק מהשמש בק"מ
        distance_km = orbit_radius * PIXEL_TO_KM / 1e6  # מיליוני ק"מ
        distance_text = f"{distance_km:.1f}M km"

        # מהירות זוויתית -> מהירות בק״מ/שנייה (פשוטה, יחסית)
        # נניח 60 FPS, v = r * ω
        omega = speed * 60  # מהירות זוויתית פר שנייה
        speed_km_s = omega * orbit_radius * PIXEL_TO_KM / 1000  
        speed_text = f"{speed_km_s:.1f} km/s"

        # כתיבה על המסך
        label_name = font.render(name, True, (255, 255, 255))
        label_dist = font.render(distance_text, True, (200, 200, 255))
        label_speed = font.render(speed_text, True, (200, 255, 200))

        screen.blit(label_name, (x - label_name.get_width() // 2, y - size - 30))
        screen.blit(label_dist, (x - label_dist.get_width() // 2, y - size - 15))
        screen.blit(label_speed, (x - label_speed.get_width() // 2, y + size + 2))

    pygame.display.flip()

pygame.quit()
sys.exit()
