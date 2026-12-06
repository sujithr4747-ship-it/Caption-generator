import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

def generate_caption(topic: str, tone: str = "upbeat") -> str:
    if not api_key:
        raise ValueError("API key not found. Check your .env file.")

    client = genai.Client(api_key=api_key)
    prompt = (
        f"Write 3 short, {tone} Instagram caption options about '{topic}'. "
        "Number them 1 to 3 and make each one distinct in style."
    )

    response = client.models.generate_content(
       model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text

def main():
    print("=== Social Media Caption Generator ===")
    print("Type 'quit' at any time to exit.\n")

    while True:
        topic = input("Enter a topic: ").strip()

        if topic.lower() == "quit":
            print("Goodbye!")
            break

        if not topic:
            print("Error: Topic cannot be empty. Please enter something.\n")
            continue

        tone = input("Choose a tone (funny / professional / casual) [default: casual]: ").strip().lower()
        if tone not in ["funny", "professional", "casual"]:
            tone = "casual"

        print("\nGenerating captions...\n")
        try:
            captions = generate_caption(topic, tone)
            print(captions)
            print("\n" + "-" * 40 + "\n")
            time.sleep(1)
        except APIError:
            print("API Error: Invalid API key or network issue. Please check your .env file.\n")
        except ValueError as ve:
            print(f"Configuration Error: {ve}\n")
        except Exception as e:
            print(f"Something went wrong: {e}\n")

if __name__ == "__main__":
    main()