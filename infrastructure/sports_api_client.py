import requests



class SportsApiClient:
    def get_live_matches(self) -> list[dict]:
        response = requests.get()
        return response.json()

    def get_line_matches(self, url: str, params: dict) -> list[dict]:
        print(params)
        if len(params) == 0:
            return []
        response = requests.get(url, params=params)
        return response.json()
