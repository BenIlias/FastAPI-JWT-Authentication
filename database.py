from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker



DATABASE_URL = "postgresql://ilias:ilias@localhost:5433/usersdb"


engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(engine, autoflush=False, autocommit=False)

def create_table():
    from auth.models import Base
    Base.metadata.create_all(bind=engine)




def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




