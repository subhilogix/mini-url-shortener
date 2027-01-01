from sqlalchemy import Column, Integer, func,String,BigInteger,Text,String,DateTime
from sqlalchemy import CheckConstraint
from app.db.base import Base

class URL(Base):
    __tablename__="urls"
    id=Column(BigInteger,primary_key=True,autoincrement=True)
    original_url=Column(Text,nullable=False)
    short_code=Column(String(10),nullable=False,unique=True)
    created_at=Column(DateTime,nullable=False,server_default=func.now())
    expires_at=Column(DateTime(timezone=True),nullable=True)
    click_count=Column(BigInteger,nullable=False,default=0)
    __table_args__=(CheckConstraint("click_count>=0",name="check_click_count_non_negative"),)

