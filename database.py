from sqlalchemy import create_engine #connect python to DB
from sqlalchemy.ext.declarative import declarative_base #create tables
from sqlalchemy.orm import sessionmaker



SQLALCHEMY_DATABASE_URL = "sqlite:///./notes.db" #SQLITE DB
#file name will be notes.db

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,connect_args={"check_same_thread":False}
#create the connection, tells where the database is,allow multiple part of code to interact with DB
    
)

SessionLocal = sessionmaker(autocommit= False,autoflush=False,bind=engine)
#autocommit= False --> changes not saved automatically
#autoflush=False --> doesn't automatically push the changes to DB
#bind=engine --> connect the session to the engine
Base = declarative_base()
#creates base class for all DB models
