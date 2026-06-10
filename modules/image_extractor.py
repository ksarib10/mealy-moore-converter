import json
import os
from PIL import Image
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_machine_from_image(image_path):

    image = Image.open(image_path)

    model = genai.GenerativeModel(
        "gemini-2.5-flash"
    )

    prompt = """
        You are reading a Mealy Machine state diagram.

        Extract every transition.

        Return ONLY a JSON array.

        Do not use markdown.
        Do not explain anything.
        Do not write any text before or after the JSON.

        Format:

        [
        {
            "current":"q0",
            "input":"0",
            "next":"q1",
            "output":"0"
        }
        ]
    """

    response = model.generate_content(
    [prompt, image]
    )

    print("\n===== GEMINI RESPONSE =====")
    print(response.text)
    print("===========================\n")

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "")
        text = text.replace("```", "")

    return json.loads(text)