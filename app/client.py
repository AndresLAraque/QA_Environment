import requests

class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_post(self, post_id):
        response = requests.get(f"{self.base_url}/posts/{post_id}")
        response.raise_for_status()
        return response.json()