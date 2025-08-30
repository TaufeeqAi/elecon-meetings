import uuid
import enum
from sqlalchemy import Column, String, Enum as SQLAlchemyEnum
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from app.models.base import Base
from app.models.association import meeting_attendees

class UserRole(str, enum.Enum):
    ATTENDEE = "attendee"
    MANAGER = "manager"

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(SQLAlchemyEnum(UserRole), nullable=False, default=UserRole.ATTENDEE)

    # Defines the relationship to meetings the user owns
    meetings = relationship("Meeting", back_populates="owner", lazy="dynamic")
    
    # Defines the many-to-many relationship for meetings the user attends
    attended_meetings = relationship(
        "Meeting",
        secondary=meeting_attendees,
        back_populates="attendees"
    )

    def __repr__(self):
        return f"<User(email='{self.email}')>"
