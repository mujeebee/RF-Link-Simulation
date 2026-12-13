import numpy as np


def levels(order):
    side = int(np.sqrt(order))
    return np.arange(-(side - 1), side, 2)


def scale(order):
    return np.sqrt(2 * (order - 1) / 3)


def random_symbols(order, shape, rng):
    lv = levels(order)
    i = rng.choice(lv, shape)
    q = rng.choice(lv, shape)
    return (i + 1j * q) / scale(order)


def add_noise(signal, snr_db, rng):
    noise_power = 10 ** (-snr_db / 10)
    noise = rng.standard_normal(signal.shape) + 1j * rng.standard_normal(signal.shape)
    return signal + noise * np.sqrt(noise_power / 2)


def decide(received, order):
    side = int(np.sqrt(order))

    def nearest(x):
        index = np.clip(np.round((x * scale(order) + side - 1) / 2), 0, side - 1)
        return index * 2 - (side - 1)

    return (nearest(received.real) + 1j * nearest(received.imag)) / scale(order)
