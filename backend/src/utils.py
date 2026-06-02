from sqlalchemy.orm import Session

async def commitDatabaseSessions(kwargs):
    db = kwargs.get("db")
    if db and isinstance(db, Session):
        db.commit()

async def rollbackDatabaseSessions(kwargs):
    db = kwargs.get("db")
    if db and isinstance(db, Session):
        db.rollback()
