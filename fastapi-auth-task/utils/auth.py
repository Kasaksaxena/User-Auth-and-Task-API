from fastapi import HTTPException,Depends,status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError,jwt
from utils.jwt import SECRET_KEY, ALGORITHM


outh2scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str=Depends(outh2scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )

        return user_id

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )

