# src/systems/stats.py
class RegionStats:
     def __init__(self):
        self.by_country = {} # страна -> {correct, total, avg_km}
def record(self, country, region, distance_km, score):
    
    c = self.by_country.setdefault(country, {'ok':0,'n':0,'km':[]})
    c['n'] += 1
    c['km'].append(distance_km)

if distance_km < 500 or score >= 4000:
    c['ok'] += 1

def percent(self, country):
    c = self.by_country[country]

    return 0 if c['n']==0 else round(100*c['ok']/c['n'])



class RoundScene:
    def __init__(self, game, location, ranked=False):
        self.ranked = ranked
        self.time_left = ROUND_TIME_RANKED if ranked else None
def update(self, dt):

    if self.ranked and self.time_left is not None:
        self.time_left -= dt
    if self.time_left <= 0:
        self.auto_submit_worst_guess()
        