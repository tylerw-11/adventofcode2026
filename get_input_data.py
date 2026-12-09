import os
import urllib.request
import sys
from dotenv import load_dotenv
from exception_wrapper import wrap_all_functions

def get_input_from_url(DAY: int, debug: bool) -> str:
    load_dotenv()
    SESSION = os.getenv("SESSION_COOKIE")
    FILE = f"input/day{DAY}_input.txt"
    
    if not os.path.exists(FILE):
        try:
            req = urllib.request.Request(
                f"https://adventofcode.com/2026/day/{DAY}/input",
                headers={
                    "Cookie": f"session={SESSION}",
                    "User-Agent": "https://github.com/tylerw-11/adventofcode",
                },
            )
            with urllib.request.urlopen(req) as resp, open(FILE, "wb") as f:
                f.write(resp.read())
        except Exception as e:
            if debug: raise e
    else:
        if debug: print("File already exists")

    return FILE

wrap_all_functions(__name__)

if __name__ == "__main__":
    debug = "-v" in sys.argv
    if sys.argv[1].isnumeric():
        DAY = int(sys.argv[1])
        get_input_from_url(DAY, True)
    else:
        print("Missing DAY")