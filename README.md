# 🎰 Stake Clone - Flask Casino Web App

A full-stack casino-style web application inspired by modern betting platforms like Stake.  
Built using **Flask, MySQL, and JavaScript**, featuring real-time games, animations, and a wallet system.

---

## 🚀 Live Features

### 🔐 Authentication System
- User Registration & Login
- Secure password hashing using Flask-Bcrypt
- Session-based authentication

---

### 💰 Wallet System
- Deposit funds
- Withdraw funds
- Real-time balance updates
- Persistent storage using MySQL

---

### 🎲 Dice Game
- Multiplier-based betting system
- Probability-driven outcomes
- 3D animated dice with sound effects
- Backend-synced win/loss calculation

---

### 💥 Crash Game (Advanced)
- Real-time **exponential multiplier growth**
- Dynamic **graph visualization (Canvas API)**
- Auto cashout feature (user-defined multiplier)
- Manual cashout system
- Realistic crash probability distribution
- Backend-integrated profit/loss handling

#### 📈 Mathematical Model:
Multiplier grows exponentially: M(t) = e^(kt)

Where:
- `t` = time
- `k` = growth constant

---

### 💣 Mines Game
- Grid-based interactive gameplay
- Risk vs reward mechanics
- Increasing multiplier per safe click
- Random mine generation

---

### 🎨 UI/UX Features
- Dark-themed modern UI
- Smooth transitions & animations
- Interactive dashboard
- Sidebar navigation system
- Game switching without reload

---

## 🛠️ Tech Stack

### Backend:
- Python (Flask)
- MySQL
- Flask-Bcrypt

### Frontend:
- HTML5
- CSS3 (Custom styling)
- JavaScript (Vanilla JS)
- Canvas API (for Crash graph)

---

## 📁 Project Structure
stake_app/
│
├── app.py # Main Flask application
├── db.py # Database connection
├── requirements.txt # Dependencies
├── README.md
│
├── templates/
│ ├── index.html
│ ├── login.html
│ ├── register.html
│ └── dashboard.html
│
└── static/
└── style.css


---

## ⚙️ Installation & Setup

1️⃣ Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/stake-clone.git
cd stake-clone
```

2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
 ```

3️⃣ Setup MySQL Database
```bash
Import the SQL file:
SOURCE gambling_db.sql;
 ```

4️⃣ Run the App
```bash
python app.py
 ```

