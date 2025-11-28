import { useState } from "react";

const API_BASE = "http://localhost:8000";

const defaultProfile = {
  business_name: "",
  business_description: "",
  target_audience: "",
  platforms: "Instagram, Facebook",
  brand_voice: "Friendly and helpful",
  main_goal: "Generate leads",
  posts_per_week: 5,
  languages: "English",
};

function App() {
  const [profile, setProfile] = useState(defaultProfile);
  const [savedBrand, setSavedBrand] = useState(null);
  const [saving, setSaving] = useState(false);

  const [weeklyPlan, setWeeklyPlan] = useState(null);
  const [planLoading, setPlanLoading] = useState(false);

  const [dailyTopic, setDailyTopic] = useState("");
  const [dailyResult, setDailyResult] = useState(null);
  const [dailyLoading, setDailyLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setProfile((prev) => ({ ...prev, [name]: value }));
  };

  const buildBrandProfileBody = () => {
    return {
      business_name: profile.business_name,
      business_description: profile.business_description,
      target_audience: profile.target_audience,
      platforms: profile.platforms
        .split(",")
        .map((p) => p.trim())
        .filter(Boolean),
      brand_voice: profile.brand_voice,
      main_goal: profile.main_goal,
      posts_per_week: Number(profile.posts_per_week || 5),
      languages: profile.languages
        .split(",")
        .map((l) => l.trim())
        .filter(Boolean),
    };
  };

  const saveBrandProfile = async () => {
    setSaving(true);
    try {
      const res = await fetch(`${API_BASE}/brand`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(buildBrandProfileBody()),
      });

      if (!res.ok) throw new Error("Failed to save brand profile");
      const data = await res.json();
      setSavedBrand(data);
    } catch (err) {
      alert(err.message);
    } finally {
      setSaving(false);
    }
  };

  const generateWeeklyPlan = async () => {
    setPlanLoading(true);
    setWeeklyPlan(null);
    try {
      const body = {
        brand_profile: buildBrandProfileBody(),
      };
      const res = await fetch(`${API_BASE}/generate/weekly-plan`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      if (!res.ok) throw new Error("Failed to generate weekly plan");
      const data = await res.json();
      setWeeklyPlan(data.plan);
    } catch (err) {
      alert(err.message);
    } finally {
      setPlanLoading(false);
    }
  };

  const generateDailyCaption = async () => {
    if (!dailyTopic.trim()) {
      alert("Enter today's topic");
      return;
    }
    setDailyLoading(true);
    setDailyResult(null);
    try {
      const brandBody = buildBrandProfileBody();
      const body = {
        brand_profile: brandBody,
        platform: brandBody.platforms[0] || "Instagram",
        today_topic: dailyTopic,
      };
      const res = await fetch(`${API_BASE}/generate/daily-caption`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      if (!res.ok) throw new Error("Failed to generate daily caption");
      const data = await res.json();
      setDailyResult(data);
    } catch (err) {
      alert(err.message);
    } finally {
      setDailyLoading(false);
    }
  };

  return (
    <div className="page">
      <div className="container">
        <header className="header">
          <div>
            <h1>VS Media SmartPost AI Agent</h1>
            <p>
              Generate a weekly content plan and daily captions from your
              brand details.
            </p>
          </div>
          {savedBrand && (
            <div className="badge">
              Brand saved · ID: <span>{savedBrand.id}</span>
            </div>
          )}
        </header>

        {/* Brand form */}
        <section className="card">
          <h2>1. Brand / Business Profile</h2>
          <div className="grid">
            <div className="field">
              <label>Business Name</label>
              <input
                name="business_name"
                value={profile.business_name}
                onChange={handleChange}
                placeholder="FitLife Coaching"
              />
            </div>

            <div className="field">
              <label>Target Audience</label>
              <input
                name="target_audience"
                value={profile.target_audience}
                onChange={handleChange}
                placeholder="25-40 yr working professionals in India"
              />
            </div>

            <div className="field full">
              <label>What do you do? (Business Description)</label>
              <textarea
                name="business_description"
                value={profile.business_description}
                onChange={handleChange}
                placeholder="We help busy professionals lose fat with home workouts and simple nutrition."
              />
            </div>

            <div className="field">
              <label>Platforms (comma separated)</label>
              <input
                name="platforms"
                value={profile.platforms}
                onChange={handleChange}
                placeholder="Instagram, Facebook"
              />
            </div>

            <div className="field">
              <label>Brand Voice</label>
              <input
                name="brand_voice"
                value={profile.brand_voice}
                onChange={handleChange}
                placeholder="Motivational and friendly"
              />
            </div>

            <div className="field">
              <label>Main Goal</label>
              <input
                name="main_goal"
                value={profile.main_goal}
                onChange={handleChange}
                placeholder="Generate leads for 1:1 coaching"
              />
            </div>

            <div className="field">
              <label>Posts per week</label>
              <input
                type="number"
                name="posts_per_week"
                value={profile.posts_per_week}
                onChange={handleChange}
              />
            </div>

            <div className="field full">
              <label>Languages (comma separated)</label>
              <input
                name="languages"
                value={profile.languages}
                onChange={handleChange}
                placeholder="English, Hindi"
              />
            </div>
          </div>

          <div className="actions">
            <button onClick={saveBrandProfile} disabled={saving}>
              {saving ? "Saving..." : "Save Brand Profile"}
            </button>
            <button
              className="secondary"
              onClick={generateWeeklyPlan}
              disabled={planLoading}
            >
              {planLoading ? "Generating Plan..." : "Generate 7-Day Plan"}
            </button>
          </div>
        </section>

        {/* Weekly plan */}
        <section>
          <h2>2. Weekly Content Plan</h2>
          {!weeklyPlan && !planLoading && (
            <p className="muted">
              Generate a plan to see 7 days of hooks, ideas and captions.
            </p>
          )}
          {weeklyPlan && (
            <div className="plan-grid">
              {weeklyPlan.map((day) => (
                <div key={day.day_number} className="plan-card">
                  <div className="plan-header">
                    <span>
                      Day {day.day_number} · {day.platform}
                    </span>
                    <span className="pill">
                      {day.content_type} · {day.content_pillar}
                    </span>
                  </div>
                  <p className="small">
                    <strong>Idea:</strong> {day.post_idea}
                  </p>
                  <p className="hook">
                    <strong>Hook:</strong> {day.hook}
                  </p>
                  <p className="caption">{day.caption}</p>
                  <p className="small">
                    <strong>CTA:</strong> {day.cta}
                  </p>
                  <p className="hashtags">
                    {day.suggested_hashtags.join(" ")}
                  </p>
                </div>
              ))}
            </div>
          )}
        </section>

        {/* Daily caption */}
        <section className="card">
          <h2>3. Daily Caption Generator</h2>
          <div className="daily-row">
            <input
              value={dailyTopic}
              onChange={(e) => setDailyTopic(e.target.value)}
              placeholder="Today's topic, e.g. How to stay consistent with workouts"
            />
            <button onClick={generateDailyCaption} disabled={dailyLoading}>
              {dailyLoading ? "Generating..." : "Generate Caption"}
            </button>
          </div>
          {dailyResult && (
            <div className="daily-output">
              <p className="hook">
                <strong>Hook:</strong> {dailyResult.hook}
              </p>
              <p className="caption">{dailyResult.caption}</p>
              <p className="small">
                <strong>CTA:</strong> {dailyResult.cta}
              </p>
              <p className="hashtags">
                {dailyResult.hashtags.join(" ")}
              </p>
            </div>
          )}
        </section>

        <footer className="footer">
          Built for generating social media content plans & captions.
        </footer>
      </div>
    </div>
  );
}

export default App;
