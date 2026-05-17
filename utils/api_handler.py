from google import genai

# Gemini API Key
API_KEY = "AIzaSyD_GCqjSk1z2M76BqkCTjyI5nh0S_664y0"

# Create Client
client = genai.Client(api_key=API_KEY)

# Fallback Responses
fallback_responses = {
    "fever": "Stay hydrated, monitor temperature, and take proper rest.",
    "cough": "Drink warm fluids and avoid cold beverages.",
    "headache": "Reduce stress and take sufficient sleep.",
    "chest pain": "Seek immediate medical attention.",
    "vomiting": "Drink ORS and stay hydrated."
}

# AI Response Function
def get_ai_response(user_input):

    prompt = f"""
    User symptoms: {user_input}

    Give short healthcare advice.
    """

    try:

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return response.text

    except Exception:

        user_input = user_input.lower()

        for keyword in fallback_responses:

            if keyword in user_input:
                return fallback_responses[keyword]

        return "Maintain hydration, eat healthy food, and consult a doctor if symptoms increase."