import numpy as np
import soundfile as sf

sr = 44100
t = np.linspace(0, 2, sr * 2)
onda = 0.5 * np.sin(2 * np.pi * 220 * t)

sf.write("seno.wav", onda, sr)
print("Listo: abre seno.wav")