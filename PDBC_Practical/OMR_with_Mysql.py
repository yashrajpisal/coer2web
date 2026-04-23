from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String , Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session

#1. DATABASE SETUP
URL = "mysql+pymysql://root:yashraj123@localhost/cric_db_mysql"

engine = create_engine(URL)

sessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

#2. The model (Table Definition) 
class Player(Base):
    __tablename__ = "data_player"
    jerNo = Column(Integer,primary_key=True)
    playerName = Column(String(100))
    avg = Column(Float)

Base.metadata.create_all(engine)

#3. FASTAPI SETUP

app = FastAPI()

#DEpendency to get database session for each request
def get_db():
    db = sessionLocal()
    try:
        yield db 
    finally:
        db.close()

#---- The API EndPoint(CURD)---
#Read: Get all players
@app.get('/players')
def read_players(db: Session = Depends(get_db)):
    return db.query(Player).all()