from db.sql.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from models.faculties import Faculties


class Students(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String)
    last_name: Mapped[str] = mapped_column(String)
    faculty_id = mapped_column(ForeignKey("faculties.id"))

    faculty: Mapped[Faculties] = relationship(back_populates="students")
