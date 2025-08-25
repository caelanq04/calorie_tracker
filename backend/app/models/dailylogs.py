import datetime
from sqlalchemy import Column, Integer, Date, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from core.database import Base


class DailyLog(Base):
    __tablename__ = "daily_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(
        UUID(as_uuid=True), ForeignKey("user.id", ondelete="CASCADE"), nullable=False
    )
    date = Column(Date, default=datetime.date.today, nullable=False)
    calories = Column(Integer, nullable=False)
    steps = Column(Integer, nullable=False)

    user = relationship("User", back_populates="daily_logs")
