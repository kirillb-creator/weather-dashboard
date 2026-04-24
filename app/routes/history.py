from fastapi import APIRouter
from app.db.database import SessionLocal
from app.models.history import SearchHistory

router = APIRouter()


@router.get("/history")
def get_history():
    db = SessionLocal()

    records = db.query(SearchHistory).all()

    result = []
    for r in records:
        result.append({
            "city": r.city,
            "timestamp": r.timestamp
        })

    db.close()
    return result