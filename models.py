from pydantic import BaseModel, Field
from typing import List, Optional

class QuestionPerformance(BaseModel):
    time_spent_seconds: int = Field(..., description="Time spent on the question in seconds")
    skill: str = Field(..., description="Specific skill tested (e.g., 'Heart of Algebra', 'Words in Context')")
    difficulty: str = Field(..., description="Difficulty level (e.g., 'Easy', 'Medium', 'Hard')")
    domain: str = Field(..., description="Domain of the question (e.g., 'Math', 'Reading and Writing')")
    subject: str = Field(..., description="Subject of the question (e.g., 'Algebra', 'Geometry', 'Literature')")
    is_correct: bool = Field(..., description="Whether the question was answered correctly")

class DailyPerformance(BaseModel):
    date: str = Field(..., description="Date of the performance data (YYYY-MM-DD)")
    questions: List[QuestionPerformance] = Field(..., description="List of questions answered on this date")

class TargetScores(BaseModel):
    overall: Optional[int] = Field(None, description="Target overall score (400-1600)")
    math: Optional[int] = Field(None, description="Target math score (200-800)")
    reading_writing: Optional[int] = Field(None, description="Target reading and writing score (200-800)")

class GuidelineRequest(BaseModel):
    user_id: str = Field(..., description="Unique identifier for the user")
    target_scores: TargetScores = Field(..., description="The user's target SAT scores")
    performance_data: List[DailyPerformance] = Field(..., description="7 days of performance data")

class GuidelineResponse(BaseModel):
    user_id: str
    guideline: str = Field(..., description="The generated SAT prep guideline")
    cached: bool = Field(False, description="Whether this response was served from cache")
