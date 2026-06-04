# Hey! You can use this Ball simulation for free without credits.Remember you will need pygame.to install pygame run this command pip install pygame
import pygame
import sys
import os

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("Free Ball Simulation!")

def resource_path(filename):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, filename)
    return filename

try:
    bounce_sound = pygame.mixer.Sound(resource_path("bounce.wav"))
    bounce_sound.set_volume(0.2)
except:
    bounce_sound = None

CENTER = pygame.math.Vector2(WIDTH // 2, HEIGHT // 2)

# RESET FUNCTION
def reset():
    return {
        "circle_radius": 300,
        "pos": pygame.math.Vector2(WIDTH // 2, HEIGHT // 2 - 100),
        "velocity": pygame.math.Vector2(4, 0),
        "ball_radius": 15,
        "trail": []
    }

state = reset()

gravity = 0.4

running = True
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Unpack state
    circle_radius = state["circle_radius"]
    pos = state["pos"]
    velocity = state["velocity"]
    ball_radius = state["ball_radius"]
    trail = state["trail"]

    # Gravity
    velocity.y += gravity
    pos += velocity

    # Save trail
    trail.append((pos.x, pos.y, ball_radius))
    if len(trail) > 30:
        trail.pop(0)

    # Collision
    dist = pos.distance_to(CENTER)
    if dist + ball_radius >= circle_radius:
        normal = (pos - CENTER).normalize()

        velocity = velocity.reflect(normal)
        velocity *= 1.02

        overlap = (dist + ball_radius) - circle_radius
        pos -= normal * overlap

        bounce_sound.play()

        # Effects
        ball_radius += 1.5
        circle_radius -= 2

    #  RESET CONDITION
    if circle_radius <= 60:
        state = reset()
        continue

    # Save updated values back
    state["circle_radius"] = circle_radius
    state["pos"] = pos
    state["velocity"] = velocity
    state["ball_radius"] = ball_radius
    state["trail"] = trail

    # Draw trail
    for i, t in enumerate(trail):
        x, y, r = t
        fade = i / len(trail)

        pygame.draw.circle(
            screen,
            (int(255 * fade), int(255 * fade), int(255 * fade)),
            (int(x), int(y)),
            int(r * 0.6)
        )

    # Draw circle
    pygame.draw.circle(screen, (0, 255, 0), CENTER, int(circle_radius), 3)

    # Draw ball
    pygame.draw.circle(screen, (255, 255, 255), (int(pos.x), int(pos.y)), int(ball_radius))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()