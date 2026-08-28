from app.schemas import BulletRewrite, ResumeAnalysis

def test_valid_schema():
    result = ResumeAnalysis(
        match_score=82,
        summary="Strong technical alignment.",
        strengths=["Python", "APIs"],
        missing_keywords=["evaluation"],
        improvement_actions=["Add an evaluation example."],
        bullet_rewrites=[BulletRewrite(
            original="Built an app",
            improved="Built a Python AI application using REST APIs.",
            reason="Adds technical specificity without inventing facts."
        )],
        interview_talking_points=["Explain the API architecture."],
        priority="Medium",
    )
    assert result.match_score == 82

def test_score_bounds():
    try:
        ResumeAnalysis(match_score=101, summary="x", strengths=["x"],
                        improvement_actions=["x"], priority="Low")
        assert False
    except ValueError:
        assert True
