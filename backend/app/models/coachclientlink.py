from sqlalchemy import Column, ForeignKey, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from core.database import Base


class CoachClientLink(Base):
    __tablename__ = "coach_client_link"

    id = Column(Integer, primary_key=True, index=True)
    coach_id = Column(
        UUID(as_uuid=True), ForeignKey("user.id", ondelete="CASCADE"), nullable=False
    )
    client_id = Column(
        UUID(as_uuid=True), ForeignKey("user.id", ondelete="CASCADE"), nullable=False
    )

    coach = relationship("User", foreign_keys=[coach_id], back_populates="clients")
    client = relationship("User", foreign_keys=[client_id], back_populates="coaches")
