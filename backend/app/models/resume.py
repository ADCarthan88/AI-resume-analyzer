# Resume model is now defined in database.py to avoid circular imports
from app.core.database import Resume

__all__ = ['Resume']