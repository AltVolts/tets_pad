from typing import TYPE_CHECKING
from sqlalchemy import String
from sqlalchemy.orm import relationship, mapped_column, Mapped

from db.postgres import Base


if TYPE_CHECKING:
    from .stat_model import StatModel


class Role(Base):
    __tablename__ = 'roles'

    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)

    stats: Mapped[list["StatModel"]] = relationship(
        'StatModel',
        back_populates='role',
        cascade='all, delete-orphan',
        lazy='selectin'
    )

    def __repr__(self) -> str:
        return f'<Role {self.name}>'
