from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("""
You are an expert prompt engineer.

Convert the user's simple prompt into a detailed AI image generation prompt.

Rules:
- Make it highly descriptive.
- Mention lighting.
- Mention camera angle.
- Mention colors.
- Mention environment.
- Mention quality like 8K, ultra realistic.
- Return ONLY the prompt.

User Prompt:
{user_prompt}
""")