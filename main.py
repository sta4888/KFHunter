import json
import os
from pprint import pprint
from dotenv import load_dotenv

load_dotenv()

from infrastructure.sports_api_client import SportsApiClient

MAIN_URL = os.getenv("MAIN_URL", "")
URL_SUB = os.getenv("URL_SUB", "")

raw = os.getenv("PARAMS", "{}")
filters = json.loads(raw)

if __name__ == '__main__':
    client = SportsApiClient()
    pprint(client.get_line_matches(MAIN_URL + URL_SUB, filters))
