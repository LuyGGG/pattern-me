import requests

class ImageValidator:
    def __init__(self, api_key):
        self.api_key = api_key

    def is_garment(self, image_path: str) -> bool:
        """
        Calls an AI API to verify image content.
        For MVP, you can use a simple Classification model.
        """
        # Placeholder for API logic (e.g., OpenAI gpt-4-vision)
        # response = client.chat.completions.create(...)
        print(f"Analyzing image: {image_path}...")
        
        # Mock Logic
        if "cat.jpg" in image_path:
            return False
        return True

    def get_style_features(self, image_path: str):
        """
        Returns style attributes for parametric mapping.
        """
        return {
            "sleeve_type": "short",
            "fit": "oversized",
            "neckline": "crew"
        }