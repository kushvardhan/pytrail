import os
from dotenv import load_dotenv
from urllib.parse import quote_plus
from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

load_dotenv()

DATABASE_PASSWORD = os.getenv("DB_PASSWORD")
DATABASE_URL = "mysql://root:%s@localhost:3306/" % quote_plus(DATABASE_PASSWORD)

engine = create_engine(DATABASE_URL)

metadata = MetaData()

sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()   