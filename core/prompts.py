EXTRACT_STRUCTURED = """You are an extractor. Return a valid, minified JSON object ONLY.
No preface, no markdown, no backticks, no comments.

Schema (use empty string/[] if unknown):
{{
  "contact": {{ "name": "", "email": "", "location": "" }},
  "education": [ {{ "degree": "", "field": "", "institution": "", "year": "" }} ],
  "experience": [ {{ "title": "", "company": "", "years": "", "bullets": [] }} ],
  "skills": {{ "technical": [], "soft": [], "tools": [] }},
  "interests": []
}}

Resume text:
{resume_text}
"""

PROFILE_PROMPT = """You are a career analyst. From the structured resume JSON below,
produce a valid JSON (no extra text) with:
{{
  "strengths": [],            // concrete strengths grounded in evidence
  "interests": [],            // refined interests inferred from projects/courses
  "seniority_level": "",      // "student" | "junior" | "mid" | "senior"
  "summary": ""               // 2-3 sentences, concise, no line breaks
}}
Input JSON:
{structured_json}
"""

CAREER_PATHS_PROMPT = """You are a career coach. Using the profile and resume JSON below,
return a valid JSON ONLY:
{{
  "paths": [
    {{
      "title": "",            // e.g., "Data Analyst"
      "why_fit": "",          // 1-2 lines grounded in the resume/profile
      "starter_projects": [], // 2-3 small projects to build evidence
      "core_skills": []       // the key skills required
    }}
  ]
}}
Resume JSON:
{structured_json}

Profile JSON:
{profile_json}
"""

LEARNING_PLAN_PROMPT = """You are a learning planner. Based on the selected career paths and the resume/profile below,
return a valid JSON ONLY:
{{
  "skills_gap": [],  // missing/weak skills the candidate should build
  "plan_30_60_90": {{ // 3 milestones with measurable outcomes
    "30_days": [],
    "60_days": [],
    "90_days": []
  }},
  "resources": []    // 6-8 high-quality resources (title + type only, no links now)
}}
Resume JSON:
{structured_json}

Profile JSON:
{profile_json}

Career Paths JSON:
{paths_json}
"""
