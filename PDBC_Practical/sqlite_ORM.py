from sqlalchemy import create_engine , Column , Integer , String , Float
from sqlalchemy.orm import declarative_base , sessionmaker

#1. The engine: Tells SQLAlchemy WHERE the database is 
#"sqlite.///sqlalchemy_test.db" create a locat file
engine = create_engine('sqlite:///test.db',echo=True) 

#2. The Base: The "Parent" class for all our tables
Base = declarative_base()

#3. The Model: Mapping a Python Class to a Database Table

class Player(Base):
    __tablename__ = 'players_data'
    jerNo = Column(Integer, primary_key=True)
    playerName = Column(String(100))
    avg = Column(Float)

#4. Create Table: SQLAlchemy generates the "CREATE TABLE " SQL for you

Base.metadata.create_all(engine)

print("Step 4 Completed: Table 'players_data' created using an ORM Model!")