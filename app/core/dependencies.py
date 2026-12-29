from typing import Annotated

from app.db.database import get_db

from fastapi import Depends

from sqlalchemy.orm import Session


DBSession = Annotated[Session, Depends(get_db)]