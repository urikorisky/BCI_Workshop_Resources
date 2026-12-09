---
sidebar_position: 6
sidebar_label: "Olimex SHIELD-EKG-EMG Guide"
---

# Rudimentary Guide: Measuring ECG with Olimex SHIELD-EKG-EMG

The **Olimex SHIELD-EKG-EMG** is a stackable Arduino shield designed for single-channel (or stacked multi-channel) **ECG** (cardiac) and **EMG** (muscle) acquisition directly on top of an **Arduino UNO**.

> [!NOTE]
> This guide covers the **Olimex SHIELD-EKG-EMG** hardware variant when a cohort uses Olimex shields instead of the **SparkFun AD8232** breakout board.

---

## ⚠️ Mandatory Safety Rules (Read Before Connecting!)

- **Battery power only:** Whenever electrodes are attached to a person, **unplug the laptop from its mains charger** (run on battery only, or use a dedicated USB power isolator).
- **Verify jumpers before seating:** Confirm the board jumpers match your cohort configuration before stacking onto the Arduino UNO.

---

## 1. Shield Seating & Jumper Configuration on Arduino UNO

1. Seat the **Olimex SHIELD-EKG-EMG** firmly and cleanly onto the **Arduino UNO** headers (verify all pins align — no shifted pins).
2. Check the onboard jumpers:
   - **Operating voltage (`3.3V / 5V`):** Match your setup (`3.3V` default or `5V` as instructed).
   - **`REF_E`:** **Closed** for a single shield (open on upper shields if stacking multiple boards).
   - **`CH_SEL`:** Defaults to analog pin **`A0`** (can be set to `A1`–`A5` when stacking multiple channels).

---

## 2. Bench Calibration Check & Electrode Placement

- For an initial bench sanity check without skin electrodes, you can probe the onboard **`CAL`** calibration signal.
- For human ECG recording: plug the electrode cable into the 3.5 mm jack and attach the 3 wet-gel pads (`RA`, `LA`, `RL/Reference`) using the same placement shown in the AD8232 guide.

---

## 3. Arduino Sketch & LSL Streaming

Flash **`Scripts/Olimex_EKG_EMG_LSL/Olimex_EKG_EMG_LSL.ino`**, which paces sampling at an exact **`250 Hz`** via `micros()` and outputs ASCII integers over **`115200 baud`** (supporting 1–6 stacked channels):

1. Upload `Scripts/Olimex_EKG_EMG_LSL/Olimex_EKG_EMG_LSL.ino` in Arduino IDE.
2. Verify the waveform in **Tools → Serial Plotter** (`115200` baud).
3. Close Serial Monitor/Plotter and run **`Scripts/serial_to_lsl_standalone.py`** to publish the LSL stream for **LabRecorder** and **`signal_analyzer.py`**.
