# Brain-Computer Interface (BCI) Workshop — Student Resources

Bilingual (**Hebrew RTL** & **English LTR**) student knowledge base, starter code, Arduino sketches, and Docusaurus documentation site for the 5-day **Introduction to Brain-Computer Interface (BCI) Workshop**.

* 🌐 **Course Website**: Configured via [`workshop.config.json`](workshop.config.json) (deployed via GitHub Pages)
* 🇮🇱 **עברית (Hebrew Docs)**: [`he/`](he/index.md)
* 🇬🇧 **English Docs**: [`i18n/en/`](i18n/en/docusaurus-plugin-content-docs/current/index.md)
* 💻 **Code & Scripts**: [`Scripts/`](Scripts/)
* 📊 **Prerecorded Datasets**: [`Prerecorded_Data/`](Prerecorded_Data/)

## Configuration & Local Preview

Edit [`workshop.config.json`](workshop.config.json) to customize the workshop title, institution, cohort label, default language (`he` or `en`), GitHub repo coordinates, ECG hardware variant (`ad8232` or `olimex`), and optional Cloudflare Analytics / Day 1 AI Tutor endpoint.

```bash
npm ci
npm run start   # local dev server (default locale)
npm run build   # production build check (both he and en)
```

For contributor and AI-agent rules, see [`AGENTS.md`](AGENTS.md).
