I built Resume Copilot, an AI powered mini app that helps tailor a resume to a specific job description.

The workflow:
Resume + Job Description → AI Analysis → Structured Feedback → Resume Improvements

It provides:
• Role alignment score
• Strengths
• Missing or weak keywords
• Prioritized actions
• Evidence based bullet rewrites
• Interview talking points

Tech stack: Python, Streamlit, OpenAI API, Pydantic, pytest.

The key engineering feature is structured output. Instead of relying on free form LLM text, I defined a Pydantic response contract and render each field separately in the UI.

Built as my AI powered mini app capstone.

#AI #OpenAI #Python #Streamlit #LLM #PromptEngineering #MachineLearning #SoftwareEngineering #NeurofiveSolutions
