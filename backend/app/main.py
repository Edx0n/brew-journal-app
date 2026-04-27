from fastapi import FastAPI
from app.routers import brews
from app.store import DB

app = FastAPI(title="Brew Journal API")

app.include_router(brews.router)

@app.get("/stats")
def get_stats():
    if not DB:
        return {"average_rating": 0}
    ratings = [b["rating"] for b in DB.values()]
    return {"average_rating": sum(ratings) / len(ratings), "total_brews": len(DB)}