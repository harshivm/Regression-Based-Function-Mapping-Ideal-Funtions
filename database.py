from sqlalchemy import create_engine, Column, Integer, Float, String, MetaData, Table
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class TestResults(Base):
    __tablename__ = "test_results"
    id = Column(Integer, primary_key=True)
    x = Column(Float)
    y = Column(Float)
    delta_y = Column(Float)
    ideal_func = Column(String)

def get_session(db_name="functions.db"):
    """Creates a SQLite database session."""
    engine = create_engine(f"sqlite:///{db_name}", echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session()
