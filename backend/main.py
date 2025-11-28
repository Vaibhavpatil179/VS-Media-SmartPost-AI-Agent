import json
import os
from typing import Any, Dict

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI

from models import (
    WeeklyPlanRequest,
    WeeklyPlanResponse,
    DailyCaptionRequest,
    DailyCaptionResponse,
    BrandProfile,
    BrandProfileInDB,
)
from prompts import build_weekly_plan_messages, build_daily_caption_messages

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY not set in .env")

client = OpenAI(api_key=api_key)

app = FastAPI(title="Social Media AI Agent")

# CORS (adjust origins for your frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------- SIMPLE PYTHON "DATABASE" ---------
# In-memory storage for brand profiles
brand_store: Dict[str, Dict[str, Any]] = {}
next_brand_id = 1


def get_new_brand_id() -> str:
    global next_brand_id
    new_id = str(next_brand_id)
    next_brand_id += 1
    return new_id


def parse_json_content(content: str) -> Dict[str, Any]:
    """Safely parse model JSON content."""
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        cleaned = content.replace("```json", "").replace("```", "").strip()
        return json.loads(cleaned)


# ---------- BRAND PROFILE "CRUD" USING PYTHON MEMORY ----------

@app.post("/brand", response_model=BrandProfileInDB)
async def create_brand_profile(profile: BrandProfile):
    """Save a brand profile in memory and return it with an ID."""
    brand_id = get_new_brand_id()
    doc = profile.model_dump()
    doc["id"] = brand_id
    brand_store[brand_id] = doc
    return BrandProfileInDB(**doc)


@app.get("/brand/{brand_id}", response_model=BrandProfileInDB)
async def get_brand_profile(brand_id: str):
    """Get a brand profile by ID from memory."""
    if brand_id not in brand_store:
        raise HTTPException(status_code=404, detail="Brand profile not found")

    doc = brand_store[brand_id]
    return BrandProfileInDB(**doc)


# ---------- GENERATION ENDPOINTS ----------

@app.post("/generate/weekly-plan", response_model=WeeklyPlanResponse)
async def generate_weekly_plan(req: WeeklyPlanRequest):
    messages = build_weekly_plan_messages(req.brand_profile)

    try:
        completion = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=messages,
            response_format={"type": "json_object"},
        )

        content = completion.choices[0].message.content
        data = parse_json_content(content)

        if "plan" not in data:
            raise ValueError("Model response missing 'plan' key")

        return WeeklyPlanResponse(plan=data["plan"])

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate/daily-caption", response_model=DailyCaptionResponse)
async def generate_daily_caption(req: DailyCaptionRequest):
    messages = build_daily_caption_messages(
        req.brand_profile, req.platform, req.today_topic
    )

    try:
        completion = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=messages,
            response_format={"type": "json_object"},
        )

        content = completion.choices[0].message.content
        data = parse_json_content(content)

        for key in ["hook", "caption", "cta", "hashtags"]:
            if key not in data:
                raise ValueError(f"Model response missing '{key}'")

        return DailyCaptionResponse(
            hook=data["hook"],
            caption=data["caption"],
            cta=data["cta"],
            hashtags=data["hashtags"],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
async def root():
    return {"status": "ok", "message": "Social Media AI Agent running"}
