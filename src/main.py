# src/main.py

import math
import pygame

from pathlib import Path

from settings import WIDTH, HEIGHT, FPS, TITLE

ASSETS = Path("assets")


def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)

    clock = pygame.time.Clock()

    running = True

    while running:
        dt = clock.tick(FPS) / 1000.0

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

        pygame.display.flip()

    pygame.quit()


# -----------------------------
# Panorama
# -----------------------------

def load_panorama(filename, w, h):
    path = ASSETS / "panoramas" / filename
    img = pygame.image.load(str(path)).convert()
    return pygame.transform.smoothscale(img, (w, h))


def draw_panorama(surface, image, rect):
    surface.blit(image, rect.topleft)
    pygame.draw.rect(surface, (255, 255, 255), rect, 2)


# -----------------------------
# Map coordinates
# -----------------------------

def pixel_to_latlon(mx, my, map_rect):
    x = (mx - map_rect.x) / map_rect.w
    y = (my - map_rect.y) / map_rect.h

    lon = x * 360.0 - 180.0
    lat = 90.0 - y * 180.0

    return lat, lon


def latlon_to_pixel(lat, lon, map_rect):
    x = (lon + 180.0) / 360.0
    y = (90.0 - lat) / 180.0

    px = map_rect.x + x * map_rect.w
    py = map_rect.y + y * map_rect.h

    return int(px), int(py)


# -----------------------------
# Scoring
# -----------------------------

import math
def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371.0
    p = math.pi / 180

    a = (
        math.sin((lat2 - lat1) * p / 2) ** 2
        + math.cos(lat1 * p)
        * math.cos(lat2 * p)
        * math.sin((lon2 - lon1) * p / 2) ** 2
    )

    return 2 * R * math.asin(math.sqrt(a))


def score_from_distance(km, max_score=5000):
    if km <= 0.05:
        return max_score

    return max(0, int(max_score * math.exp(-km / 2000)))


# -----------------------------
# Helpers
# -----------------------------

def draw_text(surface, text, pos=(20, 20), color=(255, 255, 255)):
    font = pygame.font.SysFont(None, 36)
    img = font.render(text, True, color)
    surface.blit(img, pos)


def draw_map_with_markers(surface, guess, truth):
    # Заглушка функции.
    # Здесь нужно нарисовать карту и маркеры.
    pass


# -----------------------------
# Results Scene
# -----------------------------

class ResultsScene:
    def __init__(
        self,
        game,
        location,
        guess_latlon,
        truth_latlon,
        distance_km,
        score
    ):
        self.game = game
        self.location = location
        self.guess = guess_latlon
        self.truth = truth_latlon
        self.distance_km = distance_km
        self.score = score

    def draw(self, surface):
        draw_map_with_markers(
            surface,
            self.guess,
            self.truth
        )

        draw_text(
            surface,
            f"{self.distance_km:.0f} км · {self.score} очков"
        )


if __name__ == "__main__":
    main()