from fastapi import FastAPI, HTTPException
from models import GuidelineRequest, GuidelineResponse
from cache import get_cached_guideline, set_cached_guideline
from ai_agent import generate_guideline

app = FastAPI(
    title="SAT AI Prep Guideline API",
    description="An AI agent that generates a personalized SAT prep guideline based on 7 days of performance data.",
    version="1.0.0"
)

@app.post("/guideline", response_model=GuidelineResponse)
async def create_guideline(request: GuidelineRequest):
    """
    Generate an SAT prep guideline.

    1. Checks if a recent guideline exists in the Redis cache.
    2. If found, returns it.
    3. If not, calls the Gemini AI to generate a new guideline.
    4. Caches the new guideline for 24 hours and returns it.
    """
    user_id = request.user_id

    # 1. Check Cache
    cached_guideline = get_cached_guideline(user_id)
    if cached_guideline:
        return GuidelineResponse(
            user_id=user_id,
            guideline=cached_guideline,
            cached=True
        )

    # 2. Generate Guideline if not cached
    try:
        new_guideline = generate_guideline(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    # 3. Cache the newly generated guideline
    set_cached_guideline(user_id, new_guideline)

    # 4. Return the result
    return GuidelineResponse(
        user_id=user_id,
        guideline=new_guideline,
        cached=False
    )
