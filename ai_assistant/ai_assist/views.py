from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.conf import settings
from google import genai


class AIHealthInsightView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        profile = getattr(request.user, "health_profile", None)

        if not profile:
            return Response({"error": "Health profile not found"}, status=400)

        symptoms = ", ".join(profile.symptoms) if profile.symptoms else "None"
        conditions = ", ".join(profile.health_conditions) if profile.health_conditions else "None"

        prompt = f"""
You are a health education assistant.
You do NOT diagnose or prescribe.
Use calm, supportive language.

User context:
- Pregnancy week: {profile.pregnancy_week}
- Symptoms: {symptoms}
- Known conditions: {conditions}

Tasks:
1. Explain why these symptoms may occur
2. Give exactly 3 practical daily self-care tips
3. List warning signs that require a clinic visit
4. Keep the tone reassuring and simple
"""

        try:
            client = genai.Client(api_key=settings.GEMINI_API_KEY)

            response = client.models.generate_content(
                model="gemini-1.5-flash",
                contents=prompt,
            )

            return Response({"insight": response.text}, status=200)

        except Exception as e:
            return Response({"error": str(e)}, status=500)
