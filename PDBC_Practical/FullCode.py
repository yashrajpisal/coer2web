from fastapi import FastAPI , Depends
from sqlalchemy import create_engine , Column , String , Integer , Float
from sqlalchemy.orm import declarative_base , Session, sessionmaker

# DB path
URL = "mysql+pymysql://root:yashraj123@localhost/cric_db_mysql"
# DB connection store in engine
engine = create_engine(URL)
# Bind the DB with session to perform all task / query.
sessionLocal = sessionmaker(bind = engine)
# store the return value of Dr_base in Base.
# Working : Class into Table conversion.
Base = declarative_base()

class Player(Base):
    __tablename__ = "data_player"
    jerNo = Column(Integer,primary_key=True)
    playerName = Column(String(100))
    avg = Column(Float)
# it give a copy of orignal database. In not give orignal database.
Base.metadata.create_all(engine)
app = FastAPI()

# Create a obj to access all method or attribute of sessionmaker to perform tasks
def get_db():
    db = sessionLocal()
    try:
        yield db 
    finally:
        db.close()

# Read data.
@app.get("/players")    
def read_player(db: Session = Depends(get_db)):
    return db.query(Player).all()

# Create Data.
@app.post("/players")
def create_player(jerno: int , name:str , avg:float , db:Session = Depends(get_db)):
    new_p = Player(jerNo=jerno,playerName = name,avg=avg)
    db.add(new_p)
    db.commit()
    return{"massage": f"Player {name} added!"}

# Update Data.
@app.put("/players/{jerNo}")
def update_player(jerno: int , new_avg : float , name : str , db: Session = Depends(get_db)):
    player = db.query(Player).filter(Player.jerNo==jerno).first()
    if player:
        player.avg = new_avg
        player.playerName = name
        db.commit()
        return {"message": f"Updated successfully!"}
    else:
        return {"error":"Player not found"}
    
# Delet Data.
@app.delete("/players/{jerNo}")
def delet_player(jerno:int,db:Session=Depends(get_db)):
    player = db.query(Player).filter(Player.jerNo==jerno).first()
    if player:
        db.delete(player)
        db.commit()
        return {"message":"Player Data Deleted!"}
    else:
        return {"error":"Not Found"}       