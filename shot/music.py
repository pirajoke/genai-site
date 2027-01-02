#!/usr/bin/env python3
"""Мелодия для карты «сайт рода»: site/rod-music.mp3.
Своя музыка, без чужих записей: ноты заданы ниже, звук считается формулами (шкатулка, щипок, мягкий фон).
Вальс, соль мажор, 24 такта. Карта идёт DUR = 34 с (rodmap.js), последний аккорд звучит ровно на 34-й секунде.
Семья растёт, и музыка растёт вместе с ней: сначала одна шкатулка, потом бас, фон и второй голос.
Запуск: python3 shot/music.py (нужны numpy, scipy, ffmpeg)."""
import os, subprocess, sys, wave
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR, DUR, TAIL = 44100, 34.0, 4.6
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site', 'rod-music.mp3')
rng = np.random.default_rng(1684)
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def hz(n): return 440 * 2 ** ((NAMES[n[0]] + ('#' in n) + 12 * (int(n[-1]) + 1) - 69) / 12)

# мелодия: такт = ноты «высота:длина в долях», «-» пауза
TUNE = '''D5:1 G5:.5 A5:.5 B5:1 | B5:1 A5:.5 G5:.5 E5:1 | E5:1 G5:1 C6:1 | B5:1 A5:2 |
D5:1 G5:.5 A5:.5 B5:1 | D6:1 B5:.5 A5:.5 G5:1 | A5:.5 C6:.5 B5:.5 A5:.5 F#5:1 | G5:3 |
G5:.5 F#5:.5 G5:1 B5:1 | F#5:2 D5:1 | E5:.5 F#5:.5 G5:1 C6:1 | B5:2 D5:1 |
C6:.5 B5:.5 C6:1 E6:1 | D6:2 B5:1 | C6:.5 B5:.5 A5:1 G5:1 | A5:2 D5:1 |
D5:1 G5:.5 A5:.5 B5:1 | B5:1 A5:.5 G5:.5 E5:1 | E5:1 G5:1 C6:1 | B5:1 A5:2 |
D6:1 B5:.5 D6:.5 G6:1 | E6:1 D6:.5 C6:.5 A5:1 | C6:1 B5:.5 A5:.5 E5:1 | F#5:1 A5:.5 C6:.5 B5:.5 A5:.5'''
BARS = [[(n.split(':')[0], float(n.split(':')[1])) for n in b.split()] for b in TUNE.replace('\n', ' ').split('|')]
# гармония: бас, аккорд на вторую и третью долю
G, Em, C, D, Am, Bm, GB, D7 = ('G2', 'B3 D4 G4'), ('E2', 'B3 E4 G4'), ('C3', 'C4 E4 G4'), ('D3', 'A3 D4 F#4'), ('A2', 'C4 E4 A4'), ('B2', 'B3 D4 F#4'), ('B2', 'D4 G4 B4'), ('D3', 'C4 D4 F#4')
CH = [G, Em, C, D, G, Em, D7, G, Em, Bm, C, G, Am, GB, Am, D, G, Em, C, D, GB, C, Am, D7]
assert len(BARS) == len(CH) == 24 and all(sum(d for _, d in b) == 3 for b in BARS)
# темп: ровный, два последних такта чуть замедляются, как заканчивают живьём
L = np.array([1.0] * 22 + [1.06, 1.22]); L *= DUR / L.sum(); T0 = np.concatenate([[0], np.cumsum(L)])
def at(bar, beat): return T0[bar] + L[bar] * beat / 3 if bar < 24 else DUR

N = int((DUR + TAIL) * SR); dry, wet = np.zeros((N, 2)), np.zeros((N, 2))
def put(s, t, pan, vol, send):
    i = max(0, int(t * SR)); s = s[:max(0, N - i)]; a = (pan + 1) * np.pi / 4
    st = np.stack([s * np.cos(a), s * np.sin(a)], 1) * vol
    dry[i:i + len(s)] += st; wet[i:i + len(s)] += st * send
def env(n, a): e = np.ones(n); k = max(2, int(a * SR)); e[:k] = np.linspace(0, 1, k); f = min(n, 900); e[-f:] *= np.linspace(1, 0, f); return e

def box(f, vel=1, dur=3.0):  # язычок шкатулки: чистый тон, пара обертонов металла и щелчок штифта
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n); lo = (880 / f) ** .35
    for r, a, d in ((1, 1, .46), (1.0016, .22, .95), (2.002, .17, .34), (3.01, .11, .22), (5.42, .09, .11), (6.27, .06, .08), (9.1, .025, .04)):
        if f * r < 15000: s += a * vel ** (1 + .25 * (r > 2)) * np.sin(2 * np.pi * f * r * t) * np.exp(-t / (d * lo))
    k = 260; c = rng.normal(size=k) * np.exp(-np.arange(k) / 45) * .05 * vel; s[:k] += c - c.mean()
    return s * env(n, .0015)
def pluck(f, vel=1, dur=1.6, bright=1.0):  # щипок: гармоники струны, верхние гаснут быстрее
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n); base = .85 * (196 / f) ** .3
    for k in range(1, 15):
        if f * k > 9000: break
        s += np.sin(np.pi * k * .23) / k ** (1.55 / bright) * np.sin(2 * np.pi * f * k * np.sqrt(1 + 6e-5 * k * k) * t) * np.exp(-t * (1 + .32 * (k - 1) ** 1.25) / base)
    return s * vel * env(n, .004)
def pad(f, dur):  # тёплый фон: две чуть расстроенные дудочки
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n); vib = 1.1 * np.sin(2 * np.pi * 4.6 * t) * np.clip(t / .8, 0, 1)
    for det in (-.6, .7):
        for k, a in ((1, 1), (2, .28), (3, .16), (4, .05), (5, .03)): s += a * np.sin(2 * np.pi * (f + det) * k * t + vib * .35 * k + det)
    a = int(.38 * SR); r = int(.5 * SR); e = np.ones(n); e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2; e[-r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return s * e

hum = lambda s=.006: float(rng.normal(0, s))
for b, notes in enumerate(BARS):
    beat, grow = 0, (.70, .80, .88, .95, 1.0, 1.06)[b // 4]
    for i, (n, d) in enumerate(notes):
        f, t, v = hz(n), at(b, beat) + hum(), grow * (1 if beat == 0 else .84 if beat % 1 == 0 else .74) * (1 + hum(.04))
        put(box(f, v), t, .10, .30, .55)
        if b >= 16: put(box(f / 2, v * .8, 2.4), t + .004, -.12, .15, .5)          # третий раз тема звучит в октаву
        if b in (11, 13, 15, 19) and i == 0:                                        # второй голос отвечает в длинных нотах
            for j, e in enumerate({11: ('G6', 'D6'), 13: ('G6', 'B6'), 15: ('F#6', 'A6'), 19: ('F#6', 'D6')}[b]): put(box(hz(e), .6), at(b, 1 + j * .5) + hum(), .5, .16, .8)
        beat += d
    bass, chord = CH[b]; v = (.5, .66, .74, .82, .9, .95)[b // 4]
    put(pluck(hz(bass), v, 2.0, .85), at(b, 0) + hum(), -.05, .42, .25)
    if b >= 4:
        for q in (1, 2):
            for j, n in enumerate(chord.split()): put(pluck(hz(n), v * (.9 if q == 1 else .74), 1.0), at(b, q) + j * .011 + hum(.004), -.38, .125, .4)
    if b >= 8:
        for n in chord.split()[:2]: put(pad(hz(n), L[b] + .42), T0[b] - .05, .3, .012 + .004 * (b >= 16), .6)
# последний аккорд: тоника, сыгранная перебором
for j, n in enumerate(('G2', 'D3', 'B3', 'D4', 'G4')): put(pluck(hz(n), 1, 3.2, .9), DUR + j * .028, -.2 + .1 * j, .26, .5)
for j, n in enumerate(('G5', 'B5', 'D6', 'G6')): put(box(hz(n), .95 - .08 * j, 4.2), DUR + .05 + j * .085, .1 + .1 * j, .26, .8)

# комната: мягкое эхо небольшого зала
m = int(1.9 * SR); t = np.arange(m) / SR; ir = rng.normal(size=(m, 2)) * np.exp(-t / .42)[:, None]; ir[:int(.012 * SR)] = 0
ir = sosfilt(butter(2, [220, 5200], 'band', fs=SR, output='sos'), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
mix = dry + .22 * np.stack([fftconvolve(wet[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
mix = sosfilt(butter(2, 38, 'high', fs=SR, output='sos'), mix, axis=0)
mix = np.tanh(mix / np.abs(mix).max() * 1.15); mix *= 10 ** (-3.5 / 20) / np.abs(mix).max()
f = int(1.1 * SR); mix[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))[:, None] ** 2
wav = sys.argv[1] if len(sys.argv) > 1 else '/tmp/rod-music.wav'
with wave.open(wav, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-codec:a', 'libmp3lame', '-b:a', '96k', '-map_metadata', '-1', OUT], check=True)
print(OUT, os.path.getsize(OUT) // 1024, 'КБ')
