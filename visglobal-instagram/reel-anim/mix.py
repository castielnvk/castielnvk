"""Musiqi: istifadəçinin göndərdiyi "Sad Melancholic Piano" (cleanmindsounds), əvvəldən 14 saniyə. Səs effekti yoxdur.
python3 mix.py -> mix.wav"""
import os
import numpy as np, librosa, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
SR, DUR = 48000, 14.0
y, _ = librosa.load(os.path.join(HERE, '..', 'reel-pencere', 'audio', 'user-piano.wav'), sr=SR, mono=False, duration=DUR)
n = int(SR * DUR); y = y[:, :n]
env = np.ones(y.shape[1]); f = int(SR * 2.5); env[-f:] = np.linspace(1, 0, f) ** 1.6
sf.write(os.path.join(HERE, 'mix.wav'), (y * env).T, SR, subtype='FLOAT')
print('ok')
