
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends
from sqlalchemy.orm import Session
import uuid

from database import SessionLocal, engine, Base
import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------- AUTH --------
@app.post("/login")
def login(data: dict, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == data["username"]).first()
    if not user:
        # create default user
        user = models.User(
            id=str(uuid.uuid4()),
            email="ttt@111",
            password="TTT@0112",
            role="mentor"
        )
        db.add(user)
        db.commit()
    return {"token": user.email, "role": user.role}

# -------- SESSION --------
@app.post("/sessions/create")
def create_session(data: dict, db: Session = Depends(get_db)):
    session = models.Session(
        id=str(uuid.uuid4()),
        mentor_id=data["mentor_id"],
        student_id=data["student_id"],
        status="active"
    )
    db.add(session)
    db.commit()
    return {"session_id": session.id}

# -------- WEBSOCKET --------
connections = {}

@app.websocket("/ws/{session_id}")
async def websocket(ws: WebSocket, session_id: str):
    await ws.accept()
    connections.setdefault(session_id, []).append(ws)

    try:
        while True:
            data = await ws.receive_text()
            for conn in connections[session_id]:
                await conn.send_text(data)
    except WebSocketDisconnect:
        connections[session_id].remove(ws)
