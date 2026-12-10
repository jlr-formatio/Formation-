"""Calage temporel d'un épisode. plan.py appelle say/wait/shot/mark dans l'ordre du récit."""
class Timeline:
    TAIL = 1.2  # queue de réverbération ajoutée aux répliques de la Voix de Dieu (ids g..)
    def __init__(self, durations):
        self.D = durations
        self.SPEECH = {k: (v - self.TAIL if k.startswith('g') else v) for k, v in durations.items()}
        self.place = {}; self.T = 0.0; self.M = {}; self.shots = []
        self.refrain_ids = []   # ids des lignes « Il y eut un soir… » (étalonnage + motif + médaillon)
        self.quiz = []          # instants des « ding » de la question finale
        self.extra_dings = []   # médaillons allumés sans refrain (ex. 7e jour, épisode 3)
    def say(self, i, gap=0.6):
        self.T += gap; self.place[i] = self.T; self.T += self.SPEECH[i]
    def end(self, i): return self.place[i] + self.SPEECH[i]
    def wait(self, s): self.T += s
    def mark(self, name, off=0.0): self.M[name] = self.T + off
    def shot(self, name, off=0.0):
        """Commence le plan `name` (fonction shot_<name> de shots.py, ou TITLE/ENDCARD) à T+off."""
        self.M[name] = self.T + off; self.shots.append(name)
    def finalize(self):
        self.TOTAL = round(self.T, 2)
        self.REFRAINS = [(self.place[i], self.SPEECH[i]) for i in self.refrain_ids]
        self.DINGS = [self.end(i) - 0.35 for i in self.refrain_ids] + list(self.extra_dings)
        self.QDINGS = list(self.quiz)
        self.SHOT_TIMES = []
        for k, n in enumerate(self.shots):
            s = self.M[n]; e = self.M[self.shots[k + 1]] if k + 1 < len(self.shots) else self.TOTAL
            self.SHOT_TIMES.append((n, s, e))
        assert self.TOTAL <= 178, f'épisode trop long : {self.TOTAL}s (max 2:58)'
