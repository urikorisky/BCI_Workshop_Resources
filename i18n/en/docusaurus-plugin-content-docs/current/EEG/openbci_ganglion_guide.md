---
sidebar_position: 1
sidebar_label: "OpenBCI Ganglion Guide (2-Ch)"
---

# Lab Guide: Recording EEG with OpenBCI Ganglion (2 Channels)

This guide walks you step-by-step from preparing your kit and attaching electrodes, through verifying live signal quality in **OpenBCI GUI**, to streaming data into Python over **LSL** and packing everything safely afterward.

---

## ⚠️ 4 Golden Rules Before Touching Hardware

The **OpenBCI Ganglion** boards and gold-cup electrodes are expensive, delicate lab equipment. Follow these four rules at all times:

1. **The `ON/OFF` power switch is very fragile:** Slide it **gently** only — never force it.
2. **Place the board flat on the table:** Never rest the board on top of your laptop, never place it upside down, and keep **all water bottles and drinks** off that table.
3. **Board + BLED112 dongle are an inseparable pair:** Each Bluetooth dongle (`BLED112`) belongs strictly to its matched kit box. Never mix parts across boxes, and never unplug pre-wired electrode leads from the board.
4. **Gel & electrodes — handle cleanly and gently:**
   - **Never pull on the cable** — always grip the rigid gold cup or rigid pin connector.
   - **Never dip fingers or electrodes directly into the gel jar** — transfer gel cleanly onto gauze or the cup.
   - **Conductive gel corrodes electronics** — keep gel strictly off the Ganglion board, and wipe/wash your hands before touching laptops or cables.

---

## Step 1: Subject Prep & Electrode Placement

> **Tip:** Work in **pairs** — placing forehead and earlobe electrodes on a partner is dramatically faster and cleaner than attaching them to yourself.  
> **Right order:** Attach all electrodes and lay the board flat on the table **before** powering on or opening software.

### A. Skin Prep & Batteries
1. Insert fresh batteries (from the designated EEG battery bag only) into the battery holder.
2. Remove any **makeup, facial moisturizer, or sunscreen** from the forehead attachment sites.
3. Wipe both **forehead sites** and **both earlobes** thoroughly with **70% rubbing alcohol** on gauze.
   - **Close the alcohol bottle cap immediately** (it evaporates fast).
   - Wait a few seconds for the skin to dry so medical tape adheres firmly.

### B. Placement of the 4 Electrodes (2 Active Frontal + Reference & Ground on Earlobes)

![EEG Electrode Placement — OpenBCI Ganglion (2 frontal cups threaded through headband slots + 2 earlobe cups secured with tape)](/img/ganglion_electrode_placement.jpg)

- **2 Active Electrodes (`Active Ch 1 & Ch 2`):** Threaded through the **slots of the black elastic headband** so the cups press directly and **symmetrically against the forehead** (above each eyebrow — hair-free skin; from outside you only see the back of the cup and the wire exiting the slot, with no tape needed on the forehead).
- **Reference (`REF`) & Ground (`D_G`):** Two gold-cup electrodes taped to the **earlobes** — one on each earlobe (one ear = Reference, opposite ear = Ground).
- Neatly bundle any **unused leads** to the side so they never tug on active electrodes.

### C. Applying Gel & the Earlobe "Hammock (`ערסל`)" Taping Trick

![Filling gold-cup electrodes with gel and the hammock taping method on the earlobe](/img/ganglion_hammock_taping.jpg)

1. **Fill all 4 cups flat ("level spoonful")** with conductive gel — flush to the rim with no excess mound (too little gel leaves air gaps and noise; too much squishes out and destroys tape adhesive).
2. **Forehead (black headband):** Thread both frontal cups through the headband slots and seat the band comfortably so both cups press symmetrically and firmly against the skin.
3. **Earlobes (`REF` & `GND`) — the "Hammock" tape trick:**
   - Place the cup against the earlobe with the wire pointing downward, and wrap medical tape **from the middle upward** over the cup and earlobe.
   - Pinch/snug the tape underneath the cup so it forms a **supportive hammock** holding the cup's weight.
4. **Quick check:** If the cups feel snug and stable to a light touch, contact is good.
5. **Two strict taping DON'Ts:**
   - **Never let gel touch the tape adhesive** — stickiness fails immediately.
   - **Never slide or reposition a cup after sticking it** — sliding smears gel across the skin and degrades impedance.

### D. Board Pin Connections

- **White:** Reference (`REF`, top pin)
- **Black:** Driven Ground / bias (`D_G`, top pin)
- **Purple:** Active input (`+2`, top pin)
- **Red:** Active input (`+4`, top pin)

---

## Step 2: Power-On & Pairing in OpenBCI GUI

> **Classroom Rule — Connect ONE Group at a Time!**  
> Multiple Ganglion boards advertising Bluetooth simultaneously create pairing confusion. Wait your turn, announce ***"Connecting now"*** aloud, and only then switch your board ON and pair.

Follow these steps **in exact order**:

1. Plug the paired **BLED112 USB dongle** into your laptop first.
2. **Gently** slide the Ganglion power switch to **`ON`**.
3. Launch **OpenBCI GUI**.
4. In **`System Control Panel`**:
   - Select **`LIVE (from Ganglion)`**
   - Interface: **`Bluetooth (BLED112 Dongle)`**
   - Click **`Start Search`** → select your kit's board ID → click **`Start Session`**.
5. Once the main workspace opens, click **`Start Data Stream`**.

---

## Step 3: GUI Configuration & 2 Mandatory Signal-Quality Checks

Focus on **`Time Series`**, **`FFT Plot`**, and **`Networking`**.

### A. Three Mandatory GUI Settings Before Checking Signals

1. **Turn OFF the 2 unused channels (GRAY only!):**  
   Watch out for a classic OpenBCI GUI gotcha — **any color, including BLACK, means the channel is still ON!** Click unused channel buttons until they turn **GRAY (`OFF`)** and their traces disappear from both Time Series and FFT.

   ![OpenBCI GUI channel buttons — black is still ON, only gray is OFF](/img/ganglion_gui_channel_toggle.png)

2. **Time Series vertical scale:** Set to **`Auto`** so raw signals stay visible on screen.
3. **Turn all GUI filters OFF initially:** Set **`Notch: None`** and **`Bandpass: None`**.
   > **Crucial:** GUI filters affect **display only** — data streamed to Python over LSL `TimeSeriesRaw` is always **unfiltered raw data**. If you enable display notch filtering for classroom demos, remember that powerline frequency in Israel/Europe is **`50 Hz`** (not the US `60 Hz` default).

### B. Two Mandatory FFT Sanity Checks Before Proceeding

Inspect **`FFT Plot`** (with all GUI filters OFF) and confirm it matches **Panel 1 (Green)**:

![FFT sanity check — clean 1/f + 50 Hz vs flat noisy signal vs accidentally enabled filter](/img/ganglion_fft_sanity_check.png)

1. **Clear sharp spike at `50 Hz`** — proves the electrodes and board are genuinely picking up live electrical activity from the body/room.
2. **Smooth downward $1/f$ slope** — highest power at low frequencies tapering smoothly downward toward higher frequencies.

- **Red Flag (Panel 2):** If the FFT is flat or bouncing wildly across all frequencies **with no $1/f$ slope**, the signal is unusable — fix it before proceeding (see Step 5).
- **Orange Flag (Panel 3):** If low frequencies (`< 5 Hz`) are cut flat on the left edge, a GUI bandpass/highpass filter is still enabled.

---

## Step 4: Streaming to Python via LSL

Once the signal passes both checks and **`Start Data Stream`** is active:

1. Open the **`Networking`** widget and select protocol **`LSL`**.
2. Configure **`Stream 1`** only:
   - Data Type: **`TimeSeriesRaw`**
   - Click **`Start LSL Stream`**.

> **Two rules to remember:**
> - **One stream (`Stream 1`) carries all 4 board channels** — do not create 4 separate streams. In Python, simply select the channel indices matching your wired electrodes (e.g., channels `1 & 2` or `3 & 4`, depending on your board wiring).
> - If you stop/restart LSL or reset the GUI, **restart your Python script** so it resolves the fresh stream.

---

## Step 5: Quick Troubleshooting

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| **Slow baseline drift up/down** | Static charge buildup on subject | Have the subject briefly touch a **grounded metal desk leg** to discharge static *(no need to remove shoes)*. |
| **Huge `50 Hz` hum or broadband fuzz** | Laptop charger or nearby powered electronics | **Unplug the laptop charger** (battery only) and move away from motors/pumps/appliances. |
| **Wild jumps right after attachment** | Gel settling or tense facial/jaw muscles | Wait a few seconds; ask the subject to relax their **jaw and forehead** and sit still. |
| **Dongle disappears / disconnects** | OS USB power-saving cutoff | Try another USB port; call instructor to disable USB Selective Suspend. |
| **`"Closed Port"`, `Start Search` hangs, GUI freezes, or flat noisy FFT with no $1/f$ slope** | BLE / GUI communication lockup | **Full Reset in exact order:**<br />1. **Close OpenBCI GUI completely**.<br />2. Slide Ganglion **`OFF`** (gently).<br />3. Unplug & replug the BLED112 dongle.<br />4. Slide Ganglion **`ON`**.<br />5. Relaunch **OpenBCI GUI** and reconnect. |

---

## Step 6: Teardown, Cleanup & Packing (Reverse Order!)

Complete every item before returning your kit box:

- [ ] Stop **LSL Stream**, stop **Data Stream**, and **close OpenBCI GUI**.
- [ ] **Gently** slide the Ganglion power switch to **`OFF`**.
- [ ] Remove electrodes by gripping the **rigid cup** (never pull wires!).
- [ ] **Clean gold-cup electrodes immediately** with water and soft cloth/gauze gently (no scrubbing — gold plating is ultra-thin, and dried gel corrodes cups); wipe any gel residue off the black headband.
- [ ] **Remove all batteries** and return them to the instructor for voltage checking.
- [ ] Pack **board + matched dongle + cables + headband** back into the **exact same numbered kit box**.
- [ ] Confirm **70% alcohol and gel caps are sealed tightly**.
