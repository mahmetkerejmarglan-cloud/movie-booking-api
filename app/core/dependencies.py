from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from app.models.user import User


from app.core.security import get_current_user
from app.config import settings


# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# async def get_current_user(
#     token: str = Depends(oauth2_scheme),
#     db: AsyncSession = Depends(get_db)
# ):
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials"
#     )

#     try:
#         payload = jwt.decode(
#             token,
#             settings.secret_key,
#             algorithms=[settings.algorithm]
#         )
#         user_id: str = payload.get("sub")
#         if user_id is None:
#             raise credentials_exception
#     except JWTError:
#         raise credentials_exception

#     result = await db.execute(
#         select(User).where(User.id == int(user_id))
#     )
#     user = result.scalar_one_or_none()

#     if user is None:
#         raise credentials_exception

#     return user


def require_admin(current_user = Depends(get_current_user)):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    return current_user



async def get_current_admin(
    current_user: User = Depends(get_current_user),
):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required",
        )
    return current_user