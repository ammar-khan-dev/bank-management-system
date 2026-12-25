# Bank Management System — Trendify Bank



https://github.com/user-attachments/assets/49e91576-15b5-4f3b-8144-8ea6751ddf29



> **About this project:** This is a beginner project. I built it at the start of my
> second semester in **July 2026**, for my **Programming Fundamentals Lab**, purely
> for testing and learning. I made it while learning how to build a scrolling
> website. The backend is very simple basic Python, and I learned to build the
> frontend with the help of AI. It is a learning project, not a production banking app.

A small bank website with a cinematic scrolling homepage. You can create an
account, log in, deposit and withdraw money, and see your transaction history.
Data is stored in simple JSON files.

## Screenshots

| Home | Scrolling sections |
|---|---|
| ![Home](assets/screenshot-01-home.png) | ![Scrolling](assets/screenshot-02-scroll.png) |

| Security section | Account access |
|---|---|
| ![Security](assets/screenshot-03-security.png) | ![Access](assets/screenshot-04-access.png) |

| Login | Dashboard |
|---|---|
| ![Login](assets/screenshot-05-login.png) | ![Dashboard](assets/screenshot-06-dashboard.png) |

![Transactions](assets/screenshot-07-transactions.png)

## Features

- Scrolling homepage with scene sections (GSAP ScrollTrigger + Lenis smooth scroll)
- Create account with a random 6-digit account number
- Login with hashed password (Werkzeug `generate_password_hash` / `check_password_hash`)
- Deposit and withdraw with balance checks
- Transaction history in the dashboard
- Simple JSON file storage (`accounts.json`, `transactions.json`)

## Tech Stack

- **Backend:** Python, Flask (basic, beginner level)
- **Frontend:** HTML, Tailwind CSS (CDN), GSAP, Lenis — built while learning, with AI help
- **Storage:** JSON files

## Run Locally

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

Demo account (sample data only): account number `100001`, password `demo1234`.

## Note

The homepage hero uses a background video (`static/bank-walkthrough.mp4`) that is
not included in this repository because of its size. The page still works without it.
