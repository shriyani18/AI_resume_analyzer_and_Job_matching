import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

class QuestionGenerator:
    def __init__(self, api_key=None):
        """Initialize Gemini model connection and auto-select a valid model."""
        # 1️⃣ Load API Key
        api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not api_key:
            st.error("❌ Gemini API key is missing. Please set GEMINI_API_KEY in your .env file.")
            raise ValueError("Missing Gemini API key.")

        genai.configure(api_key=api_key)

        # 2️⃣ Fetch available models safely
        try:
            available_models = [m.name for m in genai.list_models()]
            print("✅ Available Gemini models:", available_models[:10], "...")
        except Exception as e:
            st.error(f"❌ Could not list Gemini models: {e}")
            raise

        # 3️⃣ Choose best suitable model automatically
        candidates = [
            m for m in available_models
            if "models/gemini" in m
            and all(x not in m for x in ["embedding", "imagen", "veo", "learnlm"])
        ]

        # Prefer stable or latest Pro/Flash versions
        priority = ["2.5-pro", "2.5-flash", "pro-latest", "flash-latest"]
        candidates_sorted = sorted(
            candidates,
            key=lambda m: next((i for i, p in enumerate(priority) if p in m), 99)
        )

        if not candidates_sorted:
            st.error("❌ No compatible Gemini model found for your API key.")
            raise RuntimeError("No valid Gemini text generation model available.")

        self.model_name = candidates_sorted[0]
        print(f"✅ Using Gemini model: {self.model_name}")
        self.model = genai.GenerativeModel(self.model_name)

    def generate_questions(self, resume_text, num_questions=8):
        """Generate personalized interview questions based on resume text."""
        prompt = f"""
        You are an expert interview assistant. Based on the resume below,
        generate {num_questions} tailored interview questions that test
        both technical and behavioral aspects. Avoid generic or duplicate questions.

        Resume:
        {resume_text}
        """

        try:
            response = self.model.generate_content(prompt)
            text = (response.text or "").strip()
        except Exception as e:
            err = str(e).lower()
            if "429" in err or "quota" in err:
                st.warning(
                    "⚠️ Gemini API quota exceeded — please wait for your daily reset "
                    "or enable billing at [AI Studio](https://aistudio.google.com/app/apikey)."
                )
                return ["⚠️ Quota exceeded. Please try again later."]
            elif "api key" in err or "unauthorized" in err:
                st.error("❌ Invalid or missing API key. Check your .env file.")
                return ["❌ Invalid API key."]
            elif "404" in err or "not found" in err:
                st.error("❌ Selected model not found. Try creating a new API key.")
                return ["❌ Model not found. Please try again."]
            else:
                st.error(f"❌ Unexpected Gemini error: {e}")
                return [f"❌ Gemini error: {e}"]

        # Clean up questions
        questions = [q.strip("-• ").strip() for q in text.splitlines() if q.strip()]
        return questions[:num_questions]
