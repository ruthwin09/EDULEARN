import google.generativeai as genai

class GeminiService:
    def __init__(self):
        genai.configure(api_key="AQ.Ab8RN6LvFffbID01_YSV8xDP4aJjUIkA3XQIk3XhcPa6z4u-Gg")

        self.model = genai.GenerativeModel("gemini-1.5-flash")

    def generate_text(self, prompt):
        response = self.model.generate_content(prompt)
        return response.text