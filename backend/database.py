from sqlalchemy import create_engine,URL
from sqlalchemy.orm import declarative_base, sessionmaker 

DATABASE_URL =  URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="root",
    host="127.0.0.1",
    port=3306,
    database="employee_management"
)
engine = create_engine(DATABASE_URL)
session = sessionmaker(
    autocommit=False,
    autoflush=False, 
    bind=engine
)
Base = declarative_base()
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()