# 📦 Repository Documentation & Security Templates

This directory contains standardized, production-grade documentation and configuration templates tailored for each of **@dhruvion**'s public repositories.

---

## 📑 Included Templates

| Template | Target Repository | Purpose |
| :--- | :--- | :--- |
| [`chikuu-s-music-README.md`](chikuu-s-music-README.md) | `dhruvion/chikuu-s-music` | Full architecture, quickstart, and legal disclosures for the music player. |
| [`google-auth-README.md`](google-auth-README.md) | `dhruvion/google-auth` | SSO documentation, setup guide, and token safety architecture. |
| [`spark-dating-README.md`](spark-dating-README.md) | `dhruvion/spark-dating-` | Feature highlights and live demo links for the dating interface. |
| [`endless-runner-game-README.md`](endless-runner-game-README.md) | `dhruvion/endless-runner-game` | Three.js pipeline, game controls, and local runner setup. |
| [`standard-gitignore`](standard-gitignore) | *All Repositories* | Comprehensive `.gitignore` to prevent credential and cache leakage (`.env`, `node_modules`, OS files). |

---

## 🔒 Security Best Practice: Protecting `.env` in `google-auth`

In `dhruvion/google-auth`, an unencrypted `.env` file is currently present in the public repository. Even though the Supabase Anon key is intended for client access, committing `.env` files sets a bad security precedent.

**Recommended Remediation Steps:**
1. Clone the repository:
   ```bash
   git clone https://github.com/dhruvion/google-auth.git
   cd google-auth
   ```
2. Copy `standard-gitignore` as `.gitignore`:
   ```bash
   cp ../dhruvion/templates/standard-gitignore .gitignore
   ```
3. Remove `.env` from git tracking (without deleting local file):
   ```bash
   git rm --cached .env
   ```
4. Create `.env.example` with placeholder strings:
   ```env
   SUPABASE_URL="https://your-project.supabase.co"
   SUPABASE_ANON_KEY="your-anon-key"
   ```
5. Apply the `google-auth-README.md`:
   ```bash
   cp ../dhruvion/templates/google-auth-README.md README.md
   ```
6. Commit and push:
   ```bash
   git add .gitignore README.md .env.example
   git commit -m "docs: improve README and ignore sensitive environment files"
   git push origin main
   ```
