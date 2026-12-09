---
sidebar_position: 3
sidebar_label: "Neurofeedback Studio Guide"
---

# User Guide — Neurofeedback Studio: Feedback Sources, Detectors, ML/NN & Blink Gating

This guide covers the four core capabilities of **Neurofeedback Studio** (`Scripts/neurofeedback_studio.py`): selecting a feedback **`Source`**, configuring conceptual **`Detectors`**, training real-time **`ML / NN`** classifiers, and tuning **`Blink & Artifacts`** gating.

---

## 1. Feedback Source (`Source` — `Neurofeedback Control Output [0–1]`)

This dropdown chooses **which neural metric is normalized to `[0, 1]`**, displayed on the green progress meter, and broadcast over LSL on **`NeurofeedbackControl`** (to drive an actuator, game, or audiovisual feedback).

### A. Available Sources

#### Relative Band Power
> **Important distinction:** "Relative" here means **fraction of total EEG power (`1–45 Hz`)** in the measured channels — **NOT** left-vs-right asymmetry! (For example, `Relative Alpha` measures what share of total spectrum energy sits in `8–13 Hz`.)

| Menu Item | What It Measures |
|---|---|
| `Relative Alpha (8–13 Hz)` | Relative power in Alpha — relaxed wakefulness, eyes closed |
| `Relative Beta (13–30 Hz)` | Relative power in Beta — concentration, alertness, active mental effort |
| `Relative Theta (4–8 Hz)` | Relative power in Theta — drowsiness, meditation, or cognitive load |
| `Relative SMR (12–15 Hz)` | Relative power in Sensorimotor Rhythm over motor cortex at rest |
| `Relative Delta (1–4 Hz)` | Relative power in Delta — very slow waves (or eye/head motion) |
| `Relative Gamma (30–45 Hz)` | Relative power in low Gamma (also sensitive to EMG muscle tension) |

#### Spectral Ratios
| Menu Item | Formula / Interpretation |
|---|---|
| `Alpha / Beta Ratio` | Alpha-to-Beta ratio — rises with relaxation, drops during alertness |
| `Theta / Beta Ratio` | Theta-to-Beta ratio — classic attention / mind-wandering index |
| `Engagement: Beta / (Alpha + Theta)` | Cognitive engagement index — rises with focused effort |

#### Conceptual Detectors (`Detectors`)
| Menu Item | What Is Sent to Feedback |
|---|---|
| `Hemispheric Asymmetry (Configured Band)` | Asymmetry between Ch2 and Ch1 using the band and formula set in `Detectors` |
| `Frontal Alpha Asymmetry (ln Ch2 - ln Ch1)` | Classic FAA in Alpha (`8–13 Hz`): `ln(P_Ch2) - ln(P_Ch1)` |
| `ERD Desynchronization Strength (Mu/Band Drop)` | Strength (`0` to `1`) of power drop below baseline — rises during motor activation (ERD) |
| `ERD / ERS Change (% vs Baseline)` | Raw percent change vs. baseline (negative = ERD, positive = ERS) |
| `ERP Template Correlation (r)` | Correlation of the live EEG window against the active ERP template |
| `SSVEP CCA Correlation (Target Freq)` | CCA correlation at the target flicker frequency selected in `Detectors` |
| `SSVEP CCA Target Margin (Target - Best Other)` | Margin of target frequency above the strongest competing frequency |

#### ML / Neural Net Classifier
| Menu Item | What Is Sent to Feedback |
|---|---|
| `ML / Neural Net Class-1 Probability` | Instantaneous probability (`0.0–1.0`) that the current window belongs to **Class 1** |

#### Absolute Metrics & Peak Frequency
| Menu Item | What Is Sent to Feedback |
|---|---|
| `Absolute Alpha Power (uV^2)` | Raw Alpha power in `µV²` (not divided by total spectrum) |
| `Absolute Beta Power (uV^2)` | Raw Beta power in `µV²` |
| `Peak Alpha Frequency (Hz)` | Dominant frequency peak within `8–13 Hz` |

#### `Weighted Combination`
- Builds a custom feedback metric as a weighted sum of the 8 core metrics (`Relative Alpha/Beta/Theta/SMR`, `Alpha/Beta`, `Theta/Beta`, `Engagement`, `Hemispheric Asymmetry`) with weights from `-10.0` to `+10.0`.

### B. Normalization & Smoothing
- **`Normalize`:**
  - `Manual Range` — manually set `Bounds` (`Min` and `Max`) mapped to `0.0` and `1.0`.
  - `From Calibration (mean ± 2 SD)` — after running `Calibrate`, automatically sets bounds using mean ± 2 SD of clean calibration data.
- **`Invert (1-v)`:** Flips feedback direction (useful when rewarding Mu suppression / ERD or lower Theta/Beta).
- **`EMA` (`0.00–0.95`):** Exponential moving average smoothing — higher values produce smoother, calmer feedback at the cost of slightly higher lag.

---

## 2. Conceptual Detectors Tab (`Detectors`)

Configures 4 theory-driven detectors tracked in the top KPI cards or selected as the feedback `Source`:

### 1. `Hemispheric Asymmetry (Ch1 vs Ch2)`
Compares real-time power between Electrode 2 and Electrode 1:
- **`Band`:** `Alpha (8–13 Hz)` (e.g., frontal FAA), `Mu (8–12 Hz)` (motor imagery C3/C4), `Beta (13–30 Hz)`, `Theta (4–8 Hz)`, or `Broadband (1–45 Hz)`.
- **`Formula`:**
  - `Log Ratio: ln(P_Ch2) - ln(P_Ch1)` — standard FAA formulation stabilizing skewed power distributions.
  - `Normalized: (Ch2 - Ch1)/(Ch2 + Ch1)` — bounded symmetry index between `-1` and `+1`.

### 2. `ERD / ERS (Event-Related Desynchronization)`
Measures band power change relative to resting baseline (e.g., Mu suppression during movement or motor imagery):
- **`Band`:** `Mu (8–12 Hz)`, `Alpha (8–13 Hz)`, `SMR (12–15 Hz)`, `Beta (13–30 Hz)`, `Theta (4–8 Hz)`, or `Custom Band` (`Lo` / `Hi` Hz).
- **`Capture Resting Baseline Now`:** Snapshots the current PSD window as resting baseline in one click (running `Calibrate` also sets the ERD baseline).
- **`Source` options:** `ERD / ERS Change (% vs Baseline)` or `ERD Desynchronization Strength (Mu/Band Drop)` (`0.0–1.0` for drops).

### 3. `Adaptive ERP / Waveform Template Matcher`
Detects time-locked evoked potentials (ERPs) or repeating morphological waveforms:
- **Preset templates:** `P300`, `N100`, `N170`, `ERN`, `N400`, `MMN`, `QRS` (cardiac demo), plus `Custom Vector`.
- **`Bayesian Prior Weight` (`0.00–1.00`, default `0.50`):** Balances theoretical prior shape vs. participant-measured waveforms during calibration (`1.0` = strict prior, `0.0` = data only).
- **`Online EMA Anneal`:** Gradually adapts the active template toward the participant's waveform on every clean (non-blink) detection.
- **`Reset Prior`:** Restores the original theoretical template.
- **`Edit / Custom Vector...`:** Live plot comparing **Prior** (dashed gray) vs. **Active Template** (blue), parametric controls (`Polarity`, `Window (ms)`, `Latency Shift`, `Width Scale`), text/CSV vector editor (`Load CSV...` / `Export CSV...`), and **`Apply to Studio`**.

### 4. `Calibration-Free SSVEP CCA`
Uses **Canonical Correlation Analysis (CCA)** against sine/cosine harmonics of screen flicker frequencies — **zero prior training required**:
- **`Stim Freqs (Hz)`:** Comma-separated stimulus frequencies (default: `10, 12, 15`).
- **`Target (Hz)` & `Harm` (`1–5`, default `2`):** Target frequency and number of harmonics (e.g., `10 Hz` + `20 Hz`).
- Choose `SSVEP CCA Correlation (Target Freq)` or `SSVEP CCA Target Margin (Target - Best Other)` as feedback `Source`.

---

## 3. Machine Learning & Neural Nets Tab (`ML / NN`)

Trains and tests a real-time 2-class classifier (`Class 0` vs. `Class 1`, e.g., Left vs. Right hand motor imagery, or Focus vs. Rest) and demonstrates **whether training accuracy generalizes to unseen live trials**.

### A. Model Selection (`Model`)
1. **`Shrinkage LDA (16 Spectral+Asym)`** — Regularized linear classifier over **16 features**: log-power in 6 bands (`Delta`–`Gamma`) across both channels (12), 3 asymmetries (`Theta`, `Alpha`, `Beta`), and `Engagement`. Fast and robust with small trial counts.
2. **`Riemannian MDM (2x2 SPD Cov)`** — Computes `2×2` spatial covariance matrices and classifies by minimum Riemannian distance to each class geometric mean. Ideal for spatial/inter-channel patterns (e.g., motor imagery).
3. **`Compact EEGNet (PyTorch CPU)`** — Compact temporal + spatial + separable CNN running on CPU over raw 2-channel EEG windows (normalized by shared SD to preserve left/right power differences). *(Requires optional `torch`; Shrinkage LDA and Riemannian MDM work out-of-the-box with `scipy`/`numpy`.)*

### B. Workflow (`Online 2-Class Classifier & Neural Net`)
1. **Collect training examples:** While the participant performs each state, click **`+ Add Class 0 Trial`** and **`+ Add Class 1 Trial`** (captures the latest `1.5 s` clean window; minimum **3 trials per class**).
2. **Train & validate (`Train & Cross-Validate`):** Trains the model and reports Stratified K-Fold **Train CV Accuracy**. Use **`Clear Trials`** to reset.
3. **`Save Weights...` / `Load Weights...`:** Persist or reload trained model weights as JSON.
4. **Drive feedback:** Select `ML / Neural Net Class-1 Probability` as `Source` or monitor **`ML P(C1)`** in the KPI bar.

### C. Live Generalization Check (`New-Trial Generalization Check`)
- Click **`Test True=0`** or **`Test True=1`** during fresh live trials to track `Live New-Trial Accuracy` — illustrating why offline CV accuracy often drops online due to impedance drift, fatigue, and EEG non-stationarity.

---

## 4. Blink Detection & Artifact Gating Tab (`Blink & Artifacts`)

A **two-stage pipeline** distinguishing true eye blinks from sharp electrode pops or muscle bursts:
1. **EOG Bandpass (`0.5–6.0 Hz`):** Isolates slow frontal blink deflections while rejecting `<0.1 Hz` DC drift, `50 Hz` hum, and high-frequency jaw EMG (`28–60 Hz`).
2. **Morphology & Template Gate:** Checks amplitude, polarity, half-height duration (`80–650 ms`), edge slope (`uV/s`), and correlation against a canonical `360 ms` asymmetric blink template.
   - To prevent blink spikes from leaking into live feedback, the gate arms **immediately** on threshold crossing (`artifact = True`) and holds for **`Hold` ms** after confirmation.

| Parameter | Default | Role |
|---|---|---|
| `Enable Configurable Blink Detector` | Checked (`True`) | Toggles blink detection and artifact gating |
| `EOG Bandpass (Hz)` (`Lo` / `Hi`) | `0.5` – `6.0 Hz` | Causal bandpass isolating eye-blink band |
| `Amplitude Min (uV)` | `75 uV` | Minimum filtered deflection amplitude |
| `Polarity` | `Both (+/-)` | Accepted deflection polarity |
| `Duration Range (ms)` (`Min` / `Max`) | `80` – `650 ms` | Rejects `<80 ms` pops and `>650 ms` drift |
| `Min Slope (uV/s)` | `100 uV/s` | Minimum rising/falling edge slope |
| `Template Corr Min` | `0.50` | Minimum correlation to canonical `360 ms` blink template |
| `Refractory / Hold (ms)` | `300 ms` / `250 ms` | Minimum inter-blink interval / post-blink gate hold |
| `EMG Ratio Limit` | `0.45` | High-frequency (`30–45 Hz`) energy ratio flagging muscle EMG |
| `Gate Action` | `Freeze Control Value` | `Freeze Control Value`, `Zero Control Value (0.0)`, or `Flag Only (No Gate)` |

- **Classroom Interactive Demo:** Run `Scripts/blink_detector_demo.py` to explore how every bandpass and morphology threshold affects *TP / FP / Missed* detections step-by-step.
