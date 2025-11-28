from typing import List, Optional
from pydantic import BaseModel


class BrandProfile(BaseModel):
    business_name: str
    business_description: str
    target_audience: str
    platforms: List[str]  # e.g. ["Instagram", "Facebook"]
    brand_voice: str      # e.g. "Friendly and motivational"
    main_goal: str        # e.g. "Generate leads"
    posts_per_week: int
    languages: Optional[List[str]] = ["English"]


class BrandProfileInDB(BrandProfile):
    id: Optional[str] = None


class WeeklyPlanRequest(BaseModel):
    brand_profile: BrandProfile


class DailyCaptionRequest(BaseModel):
    brand_profile: BrandProfile
    platform: str
    today_topic: str  # e.g. "Benefits of my product" / "Client testimonial"


class WeeklyPlanDay(BaseModel):
    day_number: int
    platform: str
    content_type: str
    content_pillar: str
    post_idea: str
    hook: str
    caption: str
    cta: str
    suggested_hashtags: List[str]


class WeeklyPlanResponse(BaseModel):
    plan: List[WeeklyPlanDay]


class DailyCaptionResponse(BaseModel):
    hook: str
    caption: str
    cta: str
    hashtags: List[str]
