# src/systems/locations.py
import json
from pathlib import Path
from random import shuffle

def load_locations():
        path = Path('data/locations.json')
        return json.loads(path.read_text(encoding='utf-8'))['locations']

def pick_round(locations, count=5):
        pool = locations.copy()
        shuffle(pool)
        return pool[:count]