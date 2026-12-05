import os
import replicate

def generate_art(prompt: str) -> str:
    """
    Generate art using Replicate (Flux Schnell model).
    Returns a real image URL if successful.
    """

    api_key = os.getenv("REPLICATE_API_KEY")
    if not api_key:
        print("⚠ No Replicate key found — returning placeholder.")
        return "https://your-host/avatar-placeholder.jpg"

    try:
        client = replicate.Client(api_token=api_key)

        output = client.run(
            "black-forest-labs/flux-schnell:latest",
            input={"prompt": prompt}
        )

        # Replicate returns a list of URLs
        if isinstance(output, list) and len(output) > 0:
            return output[0]

        return "https://your-host/avatar-placeholder.jpg"

    except Exception as e:
        print("⚠ Image generation error:", e)
        return "https://your-host/avatar-placeholder.jpg"
