from fastapi import FastAPI

from .db import Base, engine
from .entities.comments import view as comments_view
from .entities.items import view as items_view
from .entities.likes import view as likes_view
from .entities.users import view as users_view

Base.metadata.create_all(bind=engine)

app = FastAPI(title="PetAmigo - Minimal")

app.include_router(users_view.router, prefix="/api/users", tags=["users"])
app.include_router(items_view.router, prefix="/api/items", tags=["items"])
app.include_router(likes_view.router, prefix="/api/items", tags=["likes"])
app.include_router(comments_view.router, prefix="/api/items", tags=["comments"])
