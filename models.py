from sqlalchemy import Column, Integer, Unicode, DateTime, text
from sqlalchemy.dialects.mssql import DATETIME2
from database import Base


class User(Base):
    __tablename__ = "Users"

    UserId = Column(Integer, primary_key=True, autoincrement=True)

    Name = Column(Unicode(150), nullable=False)

    Email = Column(Unicode(255), nullable=False)

    Phone = Column(Unicode(30), nullable=False)

    FatherName = Column(Unicode(150), nullable=False, server_default=text("''"))

    CreatedAt = Column(
        DATETIME2,
        nullable=False,
        server_default=text("SYSUTCDATETIME()")
    )