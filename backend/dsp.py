import numpy as np
import scipy.signal as signal
import pyloudnorm as pyln

TARGET_LUFS = -9.0

def ensure_stereo(audio):
    if audio.ndim == 1:
        return np.stack([audio, audio], axis=1)

    channels = audio.shape[1]

    if channels == 2:
        return audio

    left = np.mean(audio[:, ::2], axis=1)
    right = np.mean(audio[:, 1::2], axis=1)

    return np.stack([left, right], axis=1)

def fir_eq(audio, sr):
    taps = signal.firwin(101, [80, 16000], pass_zero=False, fs=sr)

    out = np.zeros_like(audio)

    for ch in range(audio.shape[1]):
        out[:, ch] = signal.lfilter(taps, 1.0, audio[:, ch])

    return out

def saturation(audio):
    return np.tanh(audio * 1.3)

def stereo_imager(audio):
    left = audio[:, 0]
    right = audio[:, 1]

    mid = (left + right) / 2
    side = (left - right) / 2

    side *= 1.15

    left_new = mid + side
    right_new = mid - side

    return np.stack([left_new, right_new], axis=1)

def clipper(audio):
    return np.clip(audio, -0.98, 0.98)

def lufs_normalize(audio, sr):
    meter = pyln.Meter(sr)
    loudness = meter.integrated_loudness(audio)

    return pyln.normalize.loudness(audio, loudness, TARGET_LUFS)
