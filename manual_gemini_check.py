from app.services.gemini_service import GeminiService

service = GeminiService()

answer = service.ask(
    """
You are an industrial energy efficiency expert.

What is ISO 50001?

Answer in 3 sentences.
"""
)

print(answer)