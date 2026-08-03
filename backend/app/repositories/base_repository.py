from sqlalchemy.ext.asyncio import AsyncSession


class BaseRepository:
    """
    Base repository providing access to the database session.
    """

    def __init__(self, db: AsyncSession):
        self.db = db