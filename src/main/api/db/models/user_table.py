from sqlalchemy import Column, String, Integer, DateTime
from src.main.api.db.base import Base


class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, nullable=False)
    deleted_at = Column(DateTime, nullable=False)

    def __repr__(self):
        return f'<User(id={self.id}, password={self.password}, role={self.role}, deleted_at={self.deleted_at})>'
    #Как красиво и понятно показать эту запись человеку, если напечатать её на экране
