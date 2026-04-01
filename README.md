# 🚀 Mentor–Student Real-Time Platform (FastAPI + WebRTC)

A full-stack real-time mentoring platform enabling **live coding sessions, chat, and video calls** between mentors and students.

---

## 🌟 Features

* 🔐 Authentication (JWT / Custom)
* 🧑‍🏫 Mentor–Student Session Management
* 💻 Real-Time Code Collaboration (WebSockets)
* 💬 Live Chat System
* 📹 WebRTC Video Calling (P2P)
* ⚡ FastAPI Async Backend
* 🗄️ SQLAlchemy Database (PostgreSQL Ready)

---

## 🧠 Tech Stack

### Frontend

* Next.js (React + TypeScript)
* Tailwind CSS
* WebRTC
* WebSockets

### Backend

* FastAPI
* SQLAlchemy ORM
* WebSockets (real-time communication)

### Database

* SQLite (Dev)
* PostgreSQL (Production)

---

## 📁 Project Structure

```
mentor-platform/
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   └── requirements.txt
│
├── frontend/
│   ├── pages/
│   ├── webrtc.js
│   └── package.json
│
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repo

```
git clone https://github.com/your-username/mentor-platform.git
cd mentor-platform
```

---

### 2️⃣ Run Backend

```
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend runs at:
👉 http://127.0.0.1:8000

---

### 3️⃣ Run Frontend

```
cd frontend
npm install
npm run dev
```

Frontend runs at:
👉 http://localhost:3000

---

## 🔑 Default Credentials

```
Email: ttt@111
Password: TTT@0112
```

---

## 🔄 WebSocket Events

### Chat

```
{
  "type": "chat",
  "msg": "Hello"
}
```

### Code Sync

```
{
  "type": "code",
  "content": "print('Hello')"
}
```

### WebRTC Signaling

```
{
  "type": "offer",
  "sdp": "..."
}
```

---

## 📹 WebRTC Flow

1. User A creates offer
2. Offer sent via WebSocket
3. User B sends answer
4. ICE candidates exchanged
5. Peer-to-peer connection established

---

## 🚀 Deployment

| Service  | Platform         |
| -------- | ---------------- |
| Frontend | Vercel           |
| Backend  | Render / Railway |

---

## 🧠 Future Improvements

* Monaco Editor Integration
* Redis Pub/Sub Scaling
* Recording Sessions
* AI Code Assistant
* Payment Integration (Stripe)

---

## 💼 Resume Description

> Built a real-time mentoring platform using FastAPI with WebSocket-based collaboration, WebRTC video signaling, and SQLAlchemy-powered database design.

---

## ⭐ Why This Project Stands Out

* Uses **async Python backend (rare)**
* Combines **WebSockets + WebRTC**
* Real-world system design
* Scalable architecture

---

## 👨‍💻 Author

**Tarun Tapan Tripathy**

---

⭐ Star this repo if you found it useful!
