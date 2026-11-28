#!/usr/bin/env python3
"""
GitHub Profile Dynamic Showcase Updater for @dhruvion
Safely updates the Featured Projects section in README.md with live repository metrics.
"""

import os
import re
import urllib.request
import json
from typing import Dict, Any, List

USERNAME = "dhruvion"
README_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "README.md")

# Curated metadata to enhance raw repository data
PROJECT_METADATA = {
    "chikuu-s-music": {
        "title": "Chikuu's Music Player",
        "icon": "🎵",
        "desc": "A feature-rich web music streaming player with playlist management and dark modern audio controls, backed by Supabase Auth and Storage.",
        "tags": ["JavaScript", "HTML5 Audio", "Supabase"],
        "demo": None
    },
    "endless-runner-game": {
        "title": "3D Endless Runner Game",
        "icon": "🏃",
        "desc": "An interactive browser-based 3D runner game pushing the limits of client-side canvas rendering, continuous motion loops, and obstacle mechanics.",
        "tags": ["Three.js", "JavaScript", "Canvas 3D"],
        "demo": None
    },
    "spark-dating-": {
        "title": "Spark Dating Interface",
        "icon": "💫",
        "desc": "A modern social connection and matchmaking web application featuring dynamic profile carousels, responsive mobile-first cards, and fluid interactions.",
        "tags": ["HTML5", "CSS3", "JavaScript"],
        "demo": None
    },
    "google-auth": {
        "title": "Google OAuth 2.0 Client",
        "icon": "🔐",
        "desc": "A robust implementation of Google OAuth 2.0 single sign-on authentication, token exchange handling, and secure client-side session initialization.",
        "tags": ["JavaScript", "OAuth 2.0", "Supabase Auth"],
        "demo": None
    }
}

def fetch_repos() -> List[Dict[str, Any]]:
    headers = {"User-Agent": "Dhruvion-Profile-Updater"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    
    url = f"https://api.github.com/users/{USERNAME}/repos?sort=updated&per_page=100"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as res:
            return json.loads(res.read().decode("utf-8"))
    except Exception as e:
        print(f"Warning: Failed to fetch repositories from GitHub API: {e}")
        return []

def generate_projects_table(repos: List[Dict[str, Any]]) -> str:
    # Build lookup by name
    repo_dict = {r["name"]: r for r in repos if isinstance(r, dict) and "name" in r}
    
    # We display our key showcased projects in a 2x2 responsive table
    cards = []
    for repo_name, meta in PROJECT_METADATA.items():
        repo_data = repo_dict.get(repo_name, {})
        stars = repo_data.get("stargazers_count", 0)
        repo_url = repo_data.get("html_url", f"https://github.com/{USERNAME}/{repo_name}")
        
        star_badge = f' <img src="https://img.shields.io/github/stars/{USERNAME}/{repo_name}?style=social" alt="Stars" />' if stars > 0 else ''
        
        demo_btn = ""
        if meta.get("demo"):
            demo_btn = f'''        <a href="{meta['demo']}" target="_blank">
          <img src="https://img.shields.io/badge/Live_Demo-00C7B7?style=flat-square&logo=google-chrome&logoColor=white" alt="Live Demo" />
        </a>\n'''
        
        tech_tags = " &bull; ".join([f"<code>{t}</code>" for t in meta["tags"]])
        
        card = f'''    <td width="50%" valign="top">
      <h3>{meta["icon"]} <a href="{repo_url}">{meta["title"]}</a>{star_badge}</h3>
      <p>{meta["desc"]}</p>
      <ul>
        <li><strong>Tech:</strong> {tech_tags}</li>
      </ul>
      <p>
{demo_btn}        <a href="{repo_url}">
          <img src="https://img.shields.io/badge/Source_Code-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub Repo" />
        </a>
      </p>
    </td>'''
        cards.append(card)
        
    table = "<table>\n"
    # Row 1
    table += "  <tr>\n" + cards[0] + "\n" + cards[1] + "\n  </tr>\n"
    # Row 2
    table += "  <tr>\n" + cards[2] + "\n" + cards[3] + "\n  </tr>\n"
    table += "</table>"
    return table

def update_readme():
    if not os.path.exists(README_PATH):
        print(f"Error: README not found at {README_PATH}")
        return

    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    start_marker = "<!-- START_SECTION:projects -->"
    end_marker = "<!-- END_SECTION:projects -->"

    if start_marker not in content or end_marker not in content:
        print(f"Markers not found in {README_PATH}. Skipping update.")
        return

    repos = fetch_repos()
    new_table = generate_projects_table(repos)

    pattern = re.compile(
        rf"{re.escape(start_marker)}.*?{re.escape(end_marker)}",
        re.DOTALL
    )
    replacement = f"{start_marker}\n{new_table}\n{end_marker}"
    
    updated_content = pattern.sub(replacement, content)

    if updated_content == content:
        print("No changes detected in projects section.")
        return

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(updated_content)

    print("Successfully updated README.md with live project metrics!")

if __name__ == "__main__":
    update_readme()
