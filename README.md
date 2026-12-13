# RF Link Simulation

Python simulation of two receiver and transmitter measurements used in wireless testing: EVM and receiver sensitivity.

## Files

| File | Purpose |
|---|---|
| `qam.py` | QAM symbol generation, noise and decision functions |
| `evm.py` | EVM of 16-QAM with additive noise and phase noise |
| `sensitivity.py` | Packet error rate against input power |

## Run

```
pip install -r requirements.txt
python evm.py
python sensitivity.py
```

## EVM results

| Case | SNR | Phase error (RMS) | EVM |
|---|---|---|---|
| Low noise | 35 dB | 0.5° | -34.3 dB (1.93 %) |
| More noise | 22 dB | 0.5° | -22.2 dB (7.80 %) |
| More phase noise | 35 dB | 5.0° | -21.2 dB (8.75 %) |

![Constellation](results/constellation.png)

## Sensitivity results

20 MHz bandwidth, 6 dB noise figure, noise floor -95 dBm, 8000-bit packets, 10 % PER limit.

| Modulation | Sensitivity |
|---|---|
| QPSK | -82.5 dBm |
| 16-QAM | -75.5 dBm |
| 64-QAM | -69.0 dBm |

![PER curve](results/per_curve.png)

## Assumptions

- Single-carrier symbols, not the OFDM waveform of 802.11
- No channel coding, so the values are not comparable with Wi-Fi chip datasheets
- Phase noise is modelled as an independent random phase error on each symbol
- No fading, interference or frequency offset
