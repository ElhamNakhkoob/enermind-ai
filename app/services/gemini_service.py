import json
import os

from dotenv import load_dotenv
from google import genai


class GeminiService:
    def __init__(self):
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found.")

        self.client = genai.Client(api_key=api_key)

    def ask(self, prompt: str) -> str:
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )

            return response.text

        except Exception as e:
            print(f"Gemini Error: {e}")

            return """
# AI Recommendation (Fallback)

Gemini API quota is currently unavailable.

EnerMind AI generated a fallback recommendation:

## Executive Summary

The energy performance is above the target value and requires management attention.

## Recommended Actions

1. Perform a compressed air leak detection campaign.
2. Review Significant Energy Uses (SEUs).
3. Investigate abnormal electricity consumption.
4. Update the ISO 50001 Action Plan.
5. Present the findings during the next Management Review.

## Priority

High

## Expected Benefit

Reduction in specific energy consumption and improved ISO 50001 compliance.
"""

    def ask_json(self, prompt: str):
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                },
            )

            return json.loads(response.text)

        except Exception as e:
            print(f"Gemini JSON Error: {e}")

            return {
                "status": "fallback",
                "summary": "Gemini quota exceeded.",
                "recommendations": [
                    "Inspect compressed air system",
                    "Review SEUs",
                    "Reduce electricity demand",
                ],
            }