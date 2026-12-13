import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from qam import add_noise, decide, random_symbols

BANDWIDTH_HZ = 20e6
NOISE_FIGURE_DB = 6
PACKET_BITS = 8000
PACKETS = 1000
PER_LIMIT = 0.10

noise_floor = -174 + 10 * np.log10(BANDWIDTH_HZ) + NOISE_FIGURE_DB
print(f"Noise floor: {noise_floor:.1f} dBm")

rng = np.random.default_rng(1)
plt.figure(figsize=(8, 5))

for name, order in [("QPSK", 4), ("16-QAM", 16), ("64-QAM", 64)]:
    symbols_per_packet = int(np.ceil(PACKET_BITS / np.log2(order)))
    powers = []
    per_values = []
    sensitivity = None

    for power in np.arange(-90, -59.5, 0.5):
        sent = random_symbols(order, (PACKETS, symbols_per_packet), rng)
        received = add_noise(sent, power - noise_floor, rng)
        wrong = ~np.isclose(decide(received, order), sent)
        per = np.mean(wrong.any(axis=1))

        powers.append(power)
        per_values.append(per)
        if sensitivity is None and per <= PER_LIMIT:
            sensitivity = power

    print(f"{name:7s} sensitivity: {sensitivity:.1f} dBm")
    plt.plot(powers, np.array(per_values) * 100, label=f"{name}: {sensitivity:.1f} dBm")

plt.axhline(PER_LIMIT * 100, color="k", linestyle="--", label="10 % PER limit")
plt.xlabel("Input power (dBm)")
plt.ylabel("Packet error rate (%)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("results/per_curve.png", dpi=130)
