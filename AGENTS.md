# AGENTS.md — `BCI_Workshop_Resources` (`Student_Resources`)

This repository holds the bilingual (Hebrew RTL & English LTR) Docusaurus website, student Arduino sketches, Python scripts, and sample datasets for the evergreen BCI Workshop.

## Master Governance & Change Control
Before making structural changes (scripts, slide PDFs, hardware swaps, Hub URLs, or cohort config), read:
- Workspace entry point: `../AGENTS.md`
- Full AI-Agent Manual: `../Development/AI_Agent_Manual/README.md`
- Change-Control SOPs: `../Development/AI_Agent_Manual/CHANGE_CONTROL_SOPS.md`

## Mandatory Repo Rules
1. **Strict HE ↔ EN Parity:** Every `.md`, `.mdx`, and `_category_.json` under `he/` MUST have a matching file at the exact same relative path under `i18n/en/docusaurus-plugin-content-docs/current/`.
2. **Single Source of Truth for Config:** Never hardcode institution names, cohort years, GitHub repo names, or live cloud endpoints in markdown or `.tsx` files. Read from `workshop.config.json` (via `docusaurus.config.ts` `customFields`).
3. **No Large Binaries or Unfilled Templates Broken:**
   - Never commit `.exe`, `.dmg`, `.msi`, or large installers (attach standalone binaries to `BCI_Workshop_Hub` GitHub Releases instead).
   - Keep `Prerecorded_Data/02_BNCI_Dataset_2b_Motor_Imagery/b01t_motor_imagery_exercise_student.py` as an **unfilled** student template (`TODO 5`–`TODO 11` intact).
4. **Canonical Slide PDFs Only in `static/slides/`:** Never duplicate slide PDFs inside `he/`, `i18n/en/`, or `Slides/`.

## Verification Before Committing
```powershell
npm run build
C:\BCI_Workshop\.venv\Scripts\python.exe ..\Development\Tools\audit_workshop.py
```
