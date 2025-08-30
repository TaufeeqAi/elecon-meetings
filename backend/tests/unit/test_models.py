# [cite: 524]
import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User, UserRole
from app.core.security import get_password_hash

pytestmark = pytest.mark.asyncio

async def test_user_model_creation(db_session: AsyncSession):
    email = "modeltest@example.com"
    password = "securepassword"
    
    new_user = User(
        email=email,
        hashed_password=get_password_hash(password),
        role=UserRole.MANAGER,
    )
    
    db_session.add(new_user)
    await db_session.commit()
    await db_session.refresh(new_user)
    
    assert new_user.id is not None
    assert new_user.email == email
    assert new_user.role == UserRole.MANAGER