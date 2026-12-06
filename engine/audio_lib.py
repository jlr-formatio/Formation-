"""Bande son : instruments de synthèse, bruitages, mixage. music.py de chaque épisode définit cues(A)."""
import numpy as np, os, wave, types
from scipy.signal import butter, sosfilt
SR = 48000
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11, 'Bb': 10, 'Eb': 3, 'Ab': 8, 'F#': 6, 'C#': 1}
def hz(n):
    nm, oc = n[:-1], int(n[-1]); return 440.0 * 2 ** ((12 * (oc + 1) + NOTE[nm] - 69) / 12)
def tvec(d): return np.arange(int(d * SR)) / SR
def env_ar(n, a, r):
    e = np.ones(n, np.float32); na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def harp(f, d=2.6, bright=1.0):
    t = tvec(d); s = np.zeros_like(t)
    for k in range(1, 7): s += (1 / k ** 1.5) * (bright if k > 2 else 1) * np.sin(2 * np.pi * k * f * t) * np.exp(-t * (1.4 + 0.9 * k))
    return (s * np.minimum(1, t / 0.004) * 0.5).astype(np.float32)
def bell(f, d=3.0):
    t = tvec(d); s = np.zeros_like(t)
    for (m, a, dc) in [(1, 1, 1.1), (2.0, 0.45, 1.8), (2.76, 0.32, 2.4), (4.07, 0.18, 3.2), (5.4, 0.1, 4.0)]:
        s += a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * dc)
    return (s * np.minimum(1, t / 0.002) * 0.35).astype(np.float32)
def celesta(f, d=2.0):
    t = tvec(d)
    s = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3) + 0.08 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 6)) * np.exp(-t * 1.6)
    return (s * np.minimum(1, t / 0.003) * 0.4).astype(np.float32)
def pad(freqs, d, a=1.2, r=1.5, bright=0.5, vib=0.0):
    t = tvec(d); s = np.zeros_like(t)
    for f in freqs:
        for det in (-0.003, 0.003):
            ph = 2 * np.pi * f * (1 + det) * t
            if vib: ph += np.sin(2 * np.pi * 5.0 * t + f) * 0.0006 * f
            for k in range(1, 5): s += (bright ** (k - 1)) / k * np.sin(k * ph)
    return (s / (len(freqs) * 4.0) * env_ar(len(t), a, r)).astype(np.float32)
_rng = np.random.RandomState(5)
def noise(d, lo=None, hi=None, order=2):
    x = _rng.randn(int(d * SR)).astype(np.float32)
    if lo and hi: sos = butter(order, [lo, hi], btype='band', fs=SR, output='sos')
    elif hi: sos = butter(order, hi, btype='low', fs=SR, output='sos')
    elif lo: sos = butter(order, lo, btype='high', fs=SR, output='sos')
    else: return x
    return sosfilt(sos, x).astype(np.float32)
def swell(n, peak=0.5):
    x = np.linspace(0, 1, n)
    return np.where(x < peak, np.sin(x / peak * np.pi / 2) ** 2, np.cos((x - peak) / (1 - peak) * np.pi / 2) ** 2).astype(np.float32)
def drop():
    t = tvec(0.5)
    s = np.sin(2 * np.pi * np.cumsum(1300 + 900 * np.minimum(1, t / 0.03)) / SR) * np.exp(-t * 28)
    b = np.sin(2 * np.pi * np.cumsum(320 - 170 * np.minimum(1, t / 0.12)) / SR) * np.exp(-t * 12) * 0.6
    return (s + b).astype(np.float32)
def pop(f0=520, f1=1220, d=0.18):
    t = tvec(d); return (np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * np.minimum(1, t / 0.06)) / SR) * np.exp(-t * 30)).astype(np.float32)

class Mixer:
    def __init__(self, EP):
        self.EP = EP; self.TL = EP.TL
        self.N = int((self.TL.TOTAL + 0.5) * SR)
        self.voice = np.zeros(self.N, np.float32)
        self.music = np.zeros((self.N, 2), np.float32)
        self.sfx = np.zeros((self.N, 2), np.float32)
        for (i, v, t) in EP.LINES:
            w = wave.open(os.path.join(EP.DIR, 'vo', i + '.wav'))
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            self.add(self.voice, self.TL.place[i], a)
    def add(self, buf, t, sig, pan=0.0, gain=1.0):
        i = int(t * SR)
        if i >= len(buf) or i + len(sig) <= 0: return
        s = sig
        if i < 0: s = s[-i:]; i = 0
        s = s[:len(buf) - i]
        if buf.ndim == 1: buf[i:i + len(s)] += s * gain
        else:
            l = np.cos((pan + 1) * np.pi / 4) * 1.414; r = np.sin((pan + 1) * np.pi / 4) * 1.414
            buf[i:i + len(s), 0] += s * gain * l; buf[i:i + len(s), 1] += s * gain * r
    def m(self, t, sig, pan=0.0, gain=1.0): self.add(self.music, t, sig, pan, gain)
    def x(self, t, sig, pan=0.0, gain=1.0): self.add(self.sfx, t, sig, pan, gain)
    # --- éléments standard ---
    def jingle(self, t0):
        for k, n in enumerate(['F4', 'A4', 'C5', 'F5', 'A5', 'C6']): self.m(t0 + 0.06 * k, harp(hz(n), 2.5), -0.4 + 0.16 * k, 0.32)
        for k, n in enumerate(['F5', 'A5', 'C6', 'F6']): self.m(t0 + 0.55 + 0.27 * k, bell(hz(n), 3.0), -0.2 + 0.13 * k, 0.22)
        self.m(t0, pad([hz('F3'), hz('C4'), hz('A4')], 4.2, a=0.4, r=2.0, bright=0.4), 0, 0.25)
        pg = noise(0.5, 1500, 6000) * swell(int(0.5 * SR), 0.3); self.x(t0 + 0.4, pg, 0.2, 0.10)
    def harp_bed(self, b0, b1, chords=None, step=0.43, gain=0.15, silent=(), bright=None):
        CH = chords or [['F3', 'A3', 'C4', 'F4', 'A4', 'C5'], ['D3', 'F3', 'A3', 'D4', 'F4', 'A4'], ['Bb2', 'D3', 'F3', 'Bb3', 'D4', 'F4'], ['C3', 'E3', 'G3', 'C4', 'E4', 'G4']]
        PAT = [0, 1, 2, 3, 4, 3, 2, 1]; t0 = b0; k = 0
        while t0 < b1:
            ch = CH[(k // 8) % len(CH)]
            if k % 8 == 0: self.m(t0, pad([hz(n) for n in ch[:3]], step * 8 + 1.2, a=0.8, r=1.2, bright=0.3), 0, gain * 2)
            if not any(a - 0.3 < t0 < b for (a, b) in silent):
                self.m(t0, harp(hz(ch[PAT[k % 8]]), 2.4), -0.3 + 0.6 * (PAT[k % 8] / 4), gain)
                if bright and bright[0] <= t0 < bright[1] and k % 2 == 0:
                    self.m(t0, harp(hz(ch[3 + (k // 2) % 3]) * 2, 0.8, bright=1.3), 0.4, gain * 0.47)
            t0 += step; k += 1
    def refrains(self):
        for (rs, rd) in self.TL.REFRAINS:
            for k, n in enumerate(['C6', 'A5', 'F5']): self.m(rs + 0.05 + 0.24 * k, celesta(hz(n)), 0.25 - 0.25 * k, 0.22)
            for k, n in enumerate(['F5', 'A5', 'C6']): self.m(rs + 0.40 * rd + 0.24 * k, celesta(hz(n)), -0.25 + 0.25 * k, 0.22)
        for t in self.TL.DINGS: self.x(t, bell(hz('F6'), 3.0), 0, 0.28)
        for t, n in zip(self.TL.QDINGS, ['F5', 'A5', 'C6', 'D6', 'F6']): self.x(t, bell(hz(n) * 2, 3.0), 0, 0.26)
    def good_chord(self, t):  # « Dieu vit que cela était bon »
        self.m(t - 0.1, pad([hz('F3'), hz('C4'), hz('F4'), hz('A4')], 3.2, a=0.6, r=1.8, bright=0.45), 0, 0.30)
    def waves(self, t0, t1, gain=0.035):
        while t0 < t1:
            self.x(t0, noise(3.2, 200, 3000) * swell(int(3.2 * SR), 0.35), 0.35, gain); t0 += 4.6
    def write(self, out_wav):
        act = (np.abs(self.voice) > 0.02).astype(np.float32)
        win = int(0.25 * SR); act = np.convolve(act, np.ones(win) / win, mode='same') > 0.02
        duck = sosfilt(butter(1, 3, btype='low', fs=SR, output='sos'), np.where(act, 0.5, 1.0).astype(np.float32)).astype(np.float32)
        mix = self.music * duck[:, None] + self.sfx * (0.5 + 0.5 * duck[:, None]) + self.voice[:, None] * 0.9
        fe = int(1.0 * SR); mix[-fe:] *= np.linspace(1, 0, fe)[:, None]
        mix = mix / np.max(np.abs(mix)) * 0.89
        w = wave.open(out_wav, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
