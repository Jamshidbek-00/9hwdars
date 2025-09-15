from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,sessionmaker

from sqlalchemy import create_engine,String,Integer


class Base(DeclarativeBase):
    pass

endine = create_engine("sqlite:///dev.db")

Session = sessionmaker(bind=endine)

class User(Base):
    __tablename__ = "users"
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    username:Mapped[str]  = mapped_column(String,unique=True)
    password:Mapped[str] = mapped_column(String)