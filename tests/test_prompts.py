from app.prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

def test_prompt_inputs():
    prompt = USER_PROMPT_TEMPLATE.format(
        resume="Python developer", job_description="AI Engineer", seniority="Intern"
    )
    assert "Python developer" in prompt
    assert "AI Engineer" in prompt
    assert "Intern" in prompt

def test_no_fabrication_instruction():
    assert "Never invent" in SYSTEM_PROMPT
