import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from qam import add_noise, random_symbols

ORDER = 16
SYMBOLS = 4000

cases = [
    ("Low noise", 35, 0.5),
    ("More noise", 22, 0.5),
    ("More phase noise", 35, 5.0),
]

rng = np.random.default_rng(1)
ideal = random_symbols(ORDER, SYMBOLS, rng)
fig, axes = plt.subplots(1, 3, figsize=(12, 4.3))

for ax, (name, snr_db, phase_deg) in zip(axes, cases):
    phase_error = np.radians(phase_deg) * rng.standard_normal(SYMBOLS)
    received = add_noise(ideal * np.exp(1j * phase_error), snr_db, rng)

    error_power = np.mean(np.abs(received - ideal) ** 2)
    reference_power = np.mean(np.abs(ideal) ** 2)
    evm = np.sqrt(error_power / reference_power)
    evm_db = 20 * np.log10(evm)

    print(f"{name:18s} SNR {snr_db} dB, phase noise {phase_deg} deg: "
          f"EVM {evm * 100:.2f} % ({evm_db:.1f} dB)")

    ax.plot(received.real, received.imag, ".", markersize=2)
    ax.plot(ideal.real, ideal.imag, "k+")
    ax.set_title(f"{name}\nEVM {evm_db:.1f} dB")
    ax.set_xlabel("I")
    ax.set_ylabel("Q")
    ax.set_aspect("equal")

plt.tight_layout()
plt.savefig("results/constellation.png", dpi=130)
