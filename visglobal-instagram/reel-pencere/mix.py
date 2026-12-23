"""Musiqi: Max Richter, "On the Nature of Daylight", 5:14.4-dən 14 saniyə (akkord dəyişməsindən başlayır). python3 mix.py -> mix.wav"""
import os
import numpy as np, librosa, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
SR, DUR, START = 48000, 14.0, 314.4
y, _ = librosa.load(os.path.join(HERE, 'audio', 'richter-official.mp3'), sr=SR, mono=False, offset=START, duration=DUR)
n = int(SR * DUR); y = y[:, :n]
env = np.ones(y.shape[1])
a = int(SR * .8); env[:a] = np.linspace(0, 1, a) ** 2
f = int(SR * 2.4); env[-f:] = np.linspace(1, 0, f) ** 1.6
sf.write(os.path.join(HERE, 'mix.wav'), (y * env).T, SR, subtype='FLOAT')
print('ok')
