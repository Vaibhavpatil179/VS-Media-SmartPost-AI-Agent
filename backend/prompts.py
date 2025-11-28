from models import BrandProfile


def build_weekly_plan_messages(brand: BrandProfile):
    system_msg = {
        "role": "system",
        "content": (
            "You are an expert social media content strategist and copywriter.\n"
            "You generate content plans and captions that are:\n"
            "- Aligned with the brand’s audience and goals\n"
            "- Platform-specific\n"
            "- Clear, engaging and actionable\n"
            "- Easy for a non-expert to execute\n\n"
            "Always return your response as valid JSON with this structure:\n"
            "{ \"plan\": [ {"
            "\"day_number\": 1,\n"
            "\"platform\": \"Instagram\",\n"
            "\"content_type\": \"reel\",\n"
            "\"content_pillar\": \"educational\",\n"
            "\"post_idea\": \"...\",\n"
            "\"hook\": \"...\",\n"
            "\"caption\": \"...\",\n"
            "\"cta\": \"...\",\n"
            "\"suggested_hashtags\": [\"...\", \"...\"]\n"
            "} ] }"
        ),
    }

    user_msg = {
        "role": "user",
        "content": (
            f"Brand details:\n"
            f"- Business name: {brand.business_name}\n"
            f"- What we do: {brand.business_description}\n"
            f"- Target audience: {brand.target_audience}\n"
            f"- Main platforms: {', '.join(brand.platforms)}\n"
            f"- Brand voice: {brand.brand_voice}\n"
            f"- Main goal: {brand.main_goal}\n"
            f"- Posting frequency per week: {brand.posts_per_week}\n"
            f"- Languages: {', '.join(brand.languages or [])}\n\n"
            "Task:\n"
            "Generate a 7-day social media content plan.\n"
            "For each day, include:\n"
            "- day_number (1–7)\n"
            "- platform (choose from the given platforms)\n"
            "- content_type (reel, carousel, static, story, poll, etc.)\n"
            "- content_pillar (educational, promotional, entertaining, testimonial, FAQ, etc.)\n"
            "- post_idea (1–2 sentence idea)\n"
            "- hook (strong opening line)\n"
            "- caption (3–7 lines, aligned with brand voice)\n"
            "- cta (call to action)\n"
            "- suggested_hashtags (5–12 relevant hashtags)\n"
        ),
    }

    return [system_msg, user_msg]


def build_daily_caption_messages(brand: BrandProfile, platform: str, today_topic: str):
    system_msg = {
        "role": "system",
        "content": (
            "You are a social media copywriter.\n"
            "Write short, engaging, platform-specific captions with strong hooks, "
            "clear value, and a direct call to action.\n"
            "Always respond with valid JSON:\n"
            "{\n"
            "  \"hook\": \"...\",\n"
            "  \"caption\": \"...\",\n"
            "  \"cta\": \"...\",\n"
            "  \"hashtags\": [\"...\", \"...\"]\n"
            "}"
        ),
    }

    user_msg = {
        "role": "user",
        "content": (
            f"Brand details:\n"
            f"- Business name: {brand.business_name}\n"
            f"- What we do: {brand.business_description}\n"
            f"- Target audience: {brand.target_audience}\n"
            f"- Brand voice: {brand.brand_voice}\n"
            f"- Main goal: {brand.main_goal}\n"
            f"- Platform: {platform}\n"
            f"- Languages: {', '.join(brand.languages or [])}\n\n"
            f"Today's focus or topic: {today_topic}\n\n"
            "Task:\n"
            "Write:\n"
            "1. A strong hook (max 1–2 lines)\n"
            "2. The full caption (5–10 lines, short sentences, line breaks for readability)\n"
            "3. A clear CTA aligned with the goal\n"
            "4. 7–12 hashtags\n"
        ),
    }

    return [system_msg, user_msg]
