from http.cookiejar import MozillaCookieJar
from pathlib import Path
from urllib.request import HTTPCookieProcessor, build_opener

YEAR = 2025
COOKIES_FILE = Path(__file__).parent.parent.parent / 'adventofcode.com_cookies.txt'
INPUT_FOLDER = Path(__file__).parent.parent.parent / 'inputs'


def _download_input(day: int) -> Path:
    input_file = INPUT_FOLDER / f'{day:02d}.txt'
    if input_file.exists():
        return input_file

    cookies = MozillaCookieJar(str(COOKIES_FILE))
    cookies.load(ignore_discard=True, ignore_expires=True)
    opener = build_opener(HTTPCookieProcessor(cookies))

    with opener.open(f'https://adventofcode.com/{YEAR}/day/{day}/input') as response:
        data = response.read()

    INPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    input_file.write_bytes(data)
    return input_file


def get_input(day: int) -> str:
    if not day:
        raise ValueError('Invalid day')
    input_file = _download_input(day)
    return input_file.read_text().strip()
