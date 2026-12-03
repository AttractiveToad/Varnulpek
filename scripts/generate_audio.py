"""Synthetisches Originalmotiv, ohne Samples oder fremde Aufnahmen."""
import math, struct, wave
from pathlib import Path
SR = 44100
NOTES = [329.627557, 493.883301, 739.988845, 415.304698]
samples = []
for index, frequency in enumerate(NOTES):
    for i in range(round(.28 * SR)):
        t = i / SR
        envelope = min(1, t / .015, (.28 - t) / .06)
        value = .23 * envelope * (math.sin(2*math.pi*frequency*t) + .18*math.sin(2*math.pi*2*frequency*t))
        samples.append(round(value * 32767))
    if index < len(NOTES)-1:
        samples.extend([0] * round(.09 * SR))
path = Path(__file__).resolve().parents[1] / 'site/assets/taktvio-klang.wav'
with wave.open(str(path), 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes(struct.pack('<' + 'h'*len(samples), *samples))
print(f'{path.name}: {len(samples)/SR:.2f} Sekunden')
