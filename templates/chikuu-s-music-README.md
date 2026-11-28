# 🎵 CHIKU'S PLAY &mdash; Web Music Player

An independent, non-commercial web music streaming application engineered with vanilla HTML5, CSS3, and modern JavaScript, backed by Supabase Authentication and Storage.

![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![HTML5 Audio](https://img.shields.io/badge/HTML5-Audio_API-E34F26?style=flat-square)
![Supabase](https://img.shields.io/badge/Supabase-Auth_%26_Storage-3ECF8E?style=flat-square&logo=supabase&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🌟 Key Highlights

- **Audio Playback Engine:** Custom audio streaming pipeline with scrub bar, volume normalization, and queue controls.
- **User Authentication:** Supabase-powered user registration and secure session handling.
- **Cloud Storage:** Audio track and playlist asset synchronization via Supabase Storage buckets.
- **Responsive Dark Theme:** Sleek modern interface with album art visualization and track metadata.

---

## 📁 Repository Structure

```text
chikuu-s-music/
├── index.html       # Primary music player interface
├── login.html       # Authentication portal
├── admin.html       # Dashboard / Track manager
├── js/              # Modular audio engine & Supabase scripts
├── css/             # Modern aesthetic stylesheets
├── assets/          # Static icons and media assets
├── privacy.html     # Privacy disclosure
└── terms.html       # Terms of service
```

---

## 🚀 Quickstart

1. **Clone the repo:**
   ```bash
   git clone https://github.com/dhruvion/chikuu-s-music.git
   cd chikuu-s-music
   ```

2. **Configure Supabase Credentials:**
   Update your Supabase project URL and anon public key in `js/supabase-config.js` (or environment configuration).

3. **Launch the player:**
   ```bash
   npx serve .
   ```
   Open `http://localhost:3000` to start listening.

---

## ⚖️ Disclosures

CHIKU'S PLAY is an independent developer project built for portfolio and educational demonstration.
