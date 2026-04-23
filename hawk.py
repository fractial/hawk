import re
from requests import Session

DEFAULT_BASE_URL = "https://ki-chat.hs-fulda.de"

class HAWK:
    base_url: str

    def __init__(
        self,
        base_url: str = DEFAULT_BASE_URL
    ) -> None:
        self.base_url = base_url

    def get(self, form_data: dict[str, str]) -> str:
        session = Session()
        session.headers.update({"User-Agent": "Mozilla/5.0"})

        get_response = session.get(f"{self.base_url}/login.php")
        get_response.raise_for_status()

        html = get_response.text

        hidden_inputs = re.findall(
            r'<input[^>]*type=["\']hidden["\'][^>]*name=["\']([^"\']+)["\'][^>]*value=["\']([^"\']*)["\']',
            html,
            flags=re.I
        )

        for key, value in hidden_inputs:
            form_data[key] = value
        
        post_response = session.post(
            f"{self.base_url}/login.php",
            data=form_data,
            headers={"Referer": f"{self.base_url}/login.php", "Origin": self.base_url},
            allow_redirects=True,
        )
        post_response.raise_for_status()

        return session.cookies.get_dict().get("PHPSESSID")