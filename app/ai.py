import os
from dotenv import load_dotenv
from openai import OpenAI
from .prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE
from .schemas import ResumeAnalysis

load_dotenv()

class ResumeCopilot:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is missing. Copy .env.example to .env and add your API key.")
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.client = OpenAI(api_key=api_key)

    def analyze(self, resume: str, job_description: str, seniority: str) -> ResumeAnalysis:
        prompt = USER_PROMPT_TEMPLATE.format(
            resume=resume.strip(),
            job_description=job_description.strip(),
            seniority=seniority,
        )
        response = self.client.beta.chat.completions.parse(
            model=self.model,
            temperature=0.2,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            response_format=ResumeAnalysis,
        )
        parsed = response.choices[0].message.parsed
        if parsed is None:
            raise RuntimeError("The model returned no structured analysis.")
        return parsed
