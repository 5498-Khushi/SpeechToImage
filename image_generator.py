import os
from dotenv import load_dotenv
import requests
import base64

load_dotenv()
account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID")
api_token = os.getenv("CLOUDFLARE_API_TOKEN")
if not account_id or not api_token:
    raise ValueError("Cloudflare credentials not found in .env file")

def generate_image(prompt):
    try:
        url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/black-forest-labs/flux-1-schnell"

        headers = {
            "Authorization": f"Bearer {api_token}"
        }

        payload = {
            "prompt": prompt
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        image_data = result["result"]["image"]

        image_bytes = base64.b64decode(image_data, validate=True)

        print("Image generated successfully!")

        return image_bytes

    except requests.exceptions.Timeout:
        print("Error: Cloudflare API request timed out.")

    except requests.exceptions.RequestException as e:
        print(f"Cloudflare API request failed: {e}")

    except (ValueError, KeyError) as e:
        print(f"Invalid API response: {e}")

    return None
