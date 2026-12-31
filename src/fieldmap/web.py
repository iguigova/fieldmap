"""Read JSON from the web, as one named client.

A server error, such as OpenAlex's occasional 504 on a page of works, is
tried again after each wait in turn, so one bad page does not lose a run
of hundreds. A refusal, such as a 429, is raised at once.
"""

import json
import time
import urllib.error
import urllib.request

USER_AGENT = "fieldmap/0.1"
# Seconds before each further try.
WAITS = (5, 10, 20)
SERVER_ERROR = 500


def read_json(request: urllib.request.Request) -> dict:
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def fetch_json(url: str, sleep=time.sleep) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for wait in WAITS:
        try:
            return read_json(request)
        except urllib.error.HTTPError as error:
            if error.code < SERVER_ERROR:
                raise
        sleep(wait)
    return read_json(request)
