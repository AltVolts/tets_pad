from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column

from db.postgres import Base


class StatModel(Base):
    __tablename__ = 'stats'

    path: Mapped[str] = mapped_column(String(255), nullable=False)

    role_id: Mapped[int] = mapped_column(ForeignKey('roles.id'), nullable=False)
    role: Mapped["Role"] = relationship("Role", back_populates="stats")

    def __repr__(self) -> str:
        return f'<StatModel {self.path}>'
