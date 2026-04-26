from datetime import datetime

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import Base, engine, SessionLocal
from .models import Player, Event
from .schemas import PlayerCreate, PlayerResponse, PlayerFullResponse, EventCreate, EventResponse


ALLOWED_EVENT_TYPES = ["level_started", "level_solved"]

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/players", response_model=list[PlayerResponse])
def get_players(db: Session = Depends(get_db)):
    return db.query(Player).all()


@app.post("/players", response_model=PlayerResponse, status_code=status.HTTP_201_CREATED)
def create_player(player: PlayerCreate, db: Session = Depends(get_db)):
    new_player = Player(name=player.name)
    db.add(new_player)
    db.commit()
    db.refresh(new_player)
    return new_player


@app.get("/players/{player_id}", response_model=PlayerFullResponse)
def get_player(player_id: int, db: Session = Depends(get_db)):
    player = db.query(Player).filter(Player.id == player_id).first()

    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")

    return player


@app.get("/players/{player_id}/events", response_model=list[EventResponse])
def get_player_events(player_id: int, type: str | None = None, db: Session = Depends(get_db)):
    player = db.query(Player).filter(Player.id == player_id).first()

    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")

    if type is not None and type not in ALLOWED_EVENT_TYPES:
        raise HTTPException(status_code=400, detail="Unknown event type")

    query = db.query(Event).filter(Event.player_id == player_id)

    if type is not None:
        query = query.filter(Event.type == type)

    return query.all()


@app.post("/players/{player_id}/events", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_event(player_id: int, event: EventCreate, db: Session = Depends(get_db)):
    player = db.query(Player).filter(Player.id == player_id).first()

    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")

    if event.type not in ALLOWED_EVENT_TYPES:
        raise HTTPException(status_code=400, detail="Unknown event type")

    new_event = Event(
        type=event.type,
        detail=event.detail,
        timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        player_id=player_id
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event


@app.get("/events", response_model=list[EventResponse])
def get_events(type: str | None = None, db: Session = Depends(get_db)):
    if type is not None and type not in ALLOWED_EVENT_TYPES:
        raise HTTPException(status_code=400, detail="Unknown event type")

    query = db.query(Event)

    if type is not None:
        query = query.filter(Event.type == type)

    return query.all()