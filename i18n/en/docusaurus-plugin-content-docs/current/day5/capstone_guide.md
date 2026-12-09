---
sidebar_label: "Capstone Planning & Debugging"
sidebar_position: 1
draft: false
---

# Day 5 — Capstone Project: Planning, Integration & Debugging

Today's goal is to build and demonstrate a **working, live closed-loop BCI / neurofeedback system**: live physiological signal (OpenBCI Ganglion EEG or ECG/EDA) → feature extraction → control rule → physical effector (servo, stepper, LEDs, or screen stimulus).

---

## 1. Planning via Marr's Three Levels

Before wiring hardware or writing code, answer these three questions as a group and verify your scope with the instructor:

1. **Level 1 — Computational Goal:** What is the system trying to achieve or demonstrate (product concept, user interaction, or experimental hypothesis)?
2. **Level 2 — Algorithmic / Abstract Rules:** What logical mapping links the neural/physiological state to the feedback output (thresholds, smoothing, hysteresis, blink/artifact gating)?
3. **Level 3 — Hardware & Software Implementation:**
   - **Signal & Montage:** Which sensor and exact electrode locations will you use?
   - **Feature:** Which single reliable marker will you extract (e.g., Alpha / Theta / Mu ERD / FAA / Blink / HR / EDA)?
   - **Pipeline:** `OpenBCI GUI (LSL)` → `neurofeedback_studio.py` → `lsl_to_serial.py` → `Arduino UNO + Effector`.

> **Scope Rule:** Aim for **1 reliable marker + 1 clear control rule + 1 effector**. A rock-solid, noise-resilient live demo beats an over-ambitious setup that breaks under classroom artifacts.

---

## 2. The 4-Step BCI Debugging Tree (Follow Strictly in Order)

When your closed-loop setup stops responding, **never guess** — isolate each link in the chain from skin to motor:

1. **Step 1 — Physical Contact & Power:** Check battery voltage (`> 1.4 V`), electrode adhesion/gel, and confirm the laptop charger is unplugged.
2. **Step 2 — Raw Stream & FFT:** In OpenBCI GUI (all GUI filters OFF), verify a `50 Hz` peak + smooth `1/f` downward slope, and confirm LSL `Stream 1` (`TimeSeriesRaw`) is active.
3. **Step 3 — Feature & Control Output (`[0, 1]`):** In `neurofeedback_studio.py`, verify the normalized `NeurofeedbackControl` gauge actually separates your two mental/task states (e.g., eyes closed vs. open) and freezes on blinks.
4. **Step 4 — Serial & Physical Actuator:** Confirm Arduino Serial Monitor is closed, rate-limit serial writes (`~10–15 Hz` via `lsl_to_serial.py`), and verify `Common GND` on external motor power.
