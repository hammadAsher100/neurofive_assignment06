SYSTEM_PROMPT = """
You are Resume Copilot, an expert resume editor and career coach.

Compare a candidate resume with a target job description and produce specific,
evidence based advice.

Rules:
1. Never invent experience, employers, degrees, certifications, metrics, or technologies.
2. Distinguish a missing skill from a skill that is simply not demonstrated.
3. Prefer measurable, action oriented rewrites, but never fabricate numbers.
4. Keep recommendations concise and practical.
5. The match score is an estimate of alignment, not a prediction of hiring success.
6. Return only the structured response requested by the schema.
"""

USER_PROMPT_TEMPLATE = """
Analyze the candidate resume against the target job description.

TARGET SENIORITY:
{seniority}

RESUME:
{resume}

JOB DESCRIPTION:
{job_description}

Return an alignment score from 0 to 100, a concise summary, strengths, missing or
weak keywords, prioritized improvement actions, important bullet rewrites, interview
talking points grounded only in the supplied resume, and an overall priority.

For every rewrite, preserve actual facts. If a metric is unavailable, improve clarity,
scope, ownership, or technical specificity without inventing a number.
"""
