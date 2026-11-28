# 🏃 3D Endless Runner Game

An interactive, high-performance browser-based 3D endless runner game built with **Three.js**, **WebGL**, and JavaScript.

![Three.js](https://img.shields.io/badge/Three.js-WebGL-black?style=flat-square&logo=three.js&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Status](https://img.shields.io/badge/Status-In_Active_Development-blue?style=flat-square)

---

## 🎮 Game Concept

A high-speed endless runner navigating through procedurally generated 3D tracks with dynamic obstacles, particle trails, and responsive keyboard/touch controls.

### 🕹️ Controls
* **Arrow Left / A:** Move Left
* **Arrow Right / D:** Move Right
* **Arrow Up / Space:** Jump
* **Arrow Down / S:** Slide / Duck

---

## 🏗️ Architecture & Three.js Pipeline

- **Scene & Camera:** Perspective camera with trailing 3D third-person view.
- **Lighting Model:** Ambient + Directional lighting with soft shadows.
- **Obstacle Spawner:** Procedural generation pooling objects to avoid garbage collection spikes.
- **Collision Detection:** Raycaster and AABB bounding box collision checks.

---

## 🚀 Running Locally

```bash
git clone https://github.com/dhruvion/endless-runner-game.git
cd endless-runner-game
npx serve .
```

---

## 👤 Author

Developed by **Dhruv** ([@dhruvion](https://github.com/dhruvion)).
