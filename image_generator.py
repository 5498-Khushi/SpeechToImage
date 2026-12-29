import os
from dotenv import load_dotenv
import requests
import base64

load_dotenv()
account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID")
api_token = os.getenv("CLOUDFLARE_API_TOKEN")

def generate_image(prompt):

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
        json=payload
    )

    if response.status_code == 200:
        result = response.json()
        image_data = result["result"]["image"]

        image_bytes = base64.b64decode(image_data)

        print("Image generated successfully!")

        return image_bytes

    else:
        print("Error:", response.text)
        return None