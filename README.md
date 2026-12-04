# Password-Strength-Analyzer
Dual-interface (CLI &amp; Web) password strength and entropy analyzer.

# 🛡️ Password Strength & Entropy Analyzer

A dual-interface (**Command-Line Interface & Web UI**) cybersecurity tool designed to evaluate password resilience against brute-force and dictionary attacks in real time.

🔗 **Live Web Demo:** [Click here to test the live app](https://dipika018.github.io/Password-Strength-Analyzer/)

---

## 📸 Preview

<img width="641" height="723" alt="image" src="https://github.com/user-attachments/assets/b339e386-ccc6-41f2-a248-8fcb71138c3d" />
<img width="586" height="687" alt="image" src="https://github.com/user-attachments/assets/00dfcdb6-dcd6-46e7-acf7-59f2f2810065" />
<img width="717" height="732" alt="image" src="https://github.com/user-attachments/assets/2cec4fc4-62ba-4cfc-b279-0a1010bc0b6a" />



---

## 🚀 Key Features

* **Real-Time Shannon Entropy Calculation:** Measures mathematical unpredictability in bits ($E = L \times \log_2(R)$) rather than relying solely on rigid length rules.
* **Offline Brute-Force Crack-Time Estimation:** Calculates realistic cracking times assuming a high-speed offline attacker testing 10 billion guesses per second.
* **Zero-Knowledge Client-Side Execution:** All password evaluations happen locally in the browser or terminal—sensitive input is never transmitted over a network.
* **Cryptographically Secure Password Generator:** Uses the `Web Crypto API` (`window.crypto.getRandomValues()`) instead of standard `Math.random()` to generate high-entropy credentials.
* **Breach & Pattern Detection (CLI):** Masks terminal input (`getpass`) to prevent shoulder-surfing and flags common leaked passwords and repeating character patterns.

---

## 🛠️ Tech Stack

* **Web Interface:** HTML5, CSS3, Vanilla JavaScript, Web Crypto API
* **CLI Tool:** Python 3 (`re`, `math`, `getpass` standard libraries)

---
