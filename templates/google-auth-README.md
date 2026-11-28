# 🔐 Google OAuth 2.0 & Supabase Authentication Client

A clean, modern single sign-on (SSO) client implementing Google OAuth 2.0 authentication and session management backed by Supabase.

![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Supabase](https://img.shields.io/badge/Supabase-Auth-3ECF8E?style=flat-square&logo=supabase&logoColor=white)
![OAuth 2.0](https://img.shields.io/badge/OAuth-2.0-blue?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🚀 Features

- **Google One-Tap / OAuth SSO:** Seamless login using official Google Identity Services.
- **Supabase Auth Bridge:** Automatically links and persists authorized sessions via Supabase.
- **Client-Side Session State:** Dynamic UI state updates reflecting authentication status (logged in vs logged out).
- **Secure Token Handling:** Compliant with modern web authentication standards.

---

## 📁 Project Structure

```text
google-auth/
├── index.html       # Clean authentication UI entrypoint
├── style.css        # Modern responsive dark-mode styling
├── script.js       # OAuth initialization & session logic
├── .env.example     # Environment variable template
└── .gitignore       # Prevents sensitive credentials from leaking
```

---

## 🛠️ Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/dhruvion/google-auth.git
cd google-auth
```

### 2. Environment Configuration
Copy the `.env.example` file to `.env`:
```bash
cp .env.example .env
```
Fill in your Supabase credentials:
```env
SUPABASE_URL="https://your-project-id.supabase.co"
SUPABASE_ANON_KEY="your-supabase-anon-key"
```

> ⚠️ **Security Warning:** Never commit `.env` containing sensitive credentials to GitHub. Ensure `.env` is listed in your `.gitignore`.

### 3. Running Locally
You can run this project using any static HTTP server or VS Code Live Server:
```bash
npx serve .
# or
python -m http.server 8000
```
Open `http://localhost:8000` in your browser.

---

## 🤝 Contributing & License

Built with ❤️ by **Dhruv** ([@dhruvion](https://github.com/dhruvion)). Distributed under the MIT License.
