from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

# Models will import Base, no need to import them here
# Import models in main.py or where needed for table creation