import pygame
import sys
import math

pygame.init()

# ---------------- WINDOW ----------------
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tamagotchi Cat 🐱✨")

clock = pygame.time.Clock()

# ---------------- COLORS ----------------
BG = (130, 190, 255)

FUR = (175, 150, 120)
FUR_DARK = (140, 115, 95)
WHITE = (245, 245, 245)
BLACK = (25, 25, 25)
PINK = (255, 160, 160)

# ---------------- CAT ----------------
cat_x, cat_y = 450, 330
state = "idle"

# ---------------- BUTTONS ----------------
feed_btn = pygame.Rect(40, 520, 180, 45)
play_btn = pygame.Rect(260, 520, 180, 45)
sleep_btn = pygame.Rect(480, 520, 180, 45)

font = pygame.font.SysFont("Arial", 20)

# ---------------- HELPERS ----------------
def eye_follow(mx, my, x, y):
    ang = math.atan2(my - y, mx - x)
    return math.cos(ang) * 2.5, math.sin(ang) * 2

# ---------------- CAT ----------------
def draw_cat(x, y, mouse):

    mx, my = mouse
    ex, ey = eye_follow(mx, my, x, y)

    t = pygame.time.get_ticks()

    breath = math.sin(t * 0.004) * 3
    tail = math.sin(t * 0.005) * 18
    blink = (t // 2200) % 2 == 0

    # shadow
    pygame.draw.ellipse(screen, (0,0,0,40), (x-50, y+55, 100, 18))

    # ---------------- BODY ----------------
    if state == "idle":
        offset = breath
    elif state == "eat":
        offset = math.sin(t * 0.02) * 4
    elif state == "play":
        offset = -abs(math.sin(t * 0.02)) * 15
    else:  # sleep
        offset = 5

    pygame.draw.ellipse(screen, FUR, (x-55, y-10+offset, 110, 70))
    pygame.draw.circle(screen, FUR, (x, y-50+int(offset)), 30)

    # ---------------- EARS ----------------
    pygame.draw.polygon(screen, FUR, [(x-18,y-65),(x-35,y-95),(x-8,y-75)])
    pygame.draw.polygon(screen, FUR, [(x+18,y-65),(x+35,y-95),(x+8,y-75)])

    pygame.draw.polygon(screen, PINK, [(x-20,y-70),(x-28,y-85),(x-12,y-78)])
    pygame.draw.polygon(screen, PINK, [(x+20,y-70),(x+28,y-85),(x+12,y-78)])

    # ---------------- HEAD ----------------
    head_y = y - 50 + int(offset)
    pygame.draw.circle(screen, FUR, (x, head_y), 28)

    # ---------------- EYES ----------------
    if state == "sleep":
        pygame.draw.line(screen, BLACK, (x-14,head_y),(x-4,head_y),2)
        pygame.draw.line(screen, BLACK, (x+4,head_y),(x+14,head_y),2)
    else:
        pygame.draw.circle(screen, WHITE, (x-10, head_y), 6)
        pygame.draw.circle(screen, WHITE, (x+10, head_y), 6)

        pygame.draw.circle(screen, BLACK,
            (x-10+int(ex), head_y+int(ey)), 3)
        pygame.draw.circle(screen, BLACK,
            (x+10+int(ex), head_y+int(ey)), 3)

    # nose
    pygame.draw.circle(screen, PINK, (x, head_y+10), 3)

    # mouth
    if state == "eat":
        pygame.draw.circle(screen, BLACK, (x, head_y+15), 3)
    else:
        pygame.draw.arc(screen, BLACK, (x-10,head_y+8,20,10), 3.14, 0, 2)

    # whiskers
    pygame.draw.line(screen, BLACK, (x-10,head_y+5),(x-30,head_y),1)
    pygame.draw.line(screen, BLACK, (x+10,head_y+5),(x+30,head_y),1)

    # ---------------- LEGS ----------------
    pygame.draw.rect(screen, FUR_DARK, (x-30, y+40, 10, 18))
    pygame.draw.rect(screen, FUR_DARK, (x+20, y+40, 10, 18))

    # ---------------- TAIL ----------------
    pygame.draw.line(screen, FUR_DARK,
        (x+55, y+20),
        (x+90, y+20+int(tail)), 5)

# ---------------- STATE ----------------
def set_state(s):
    global state
    state = s

# ---------------- LOOP ----------------
running = True

while running:
    screen.fill(BG)

    mouse = pygame.mouse.get_pos()
    click = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            click = True

    # ---------------- BUTTONS ----------------
    if click:
        if feed_btn.collidepoint(mouse):
            set_state("eat")
        if play_btn.collidepoint(mouse):
            set_state("play")
        if sleep_btn.collidepoint(mouse):
            set_state("sleep")

    # ---------------- AUTO RETURN IDLE ----------------
    if state != "idle":
        if pygame.time.get_ticks() % 5000 < 20:
            state = "idle"

    # ---------------- DRAW ----------------
    draw_cat(cat_x, cat_y, mouse)

    # ---------------- UI ----------------
    screen.blit(font.render(state.upper(), True, WHITE), (20, 20))

    pygame.draw.rect(screen, (70,70,70), feed_btn)
    pygame.draw.rect(screen, (70,70,70), play_btn)
    pygame.draw.rect(screen, (70,70,70), sleep_btn)

    screen.blit(font.render("FEED", True, WHITE), (100, 535))
    screen.blit(font.render("PLAY", True, WHITE), (320, 535))
    screen.blit(font.render("SLEEP", True, WHITE), (520, 535))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()