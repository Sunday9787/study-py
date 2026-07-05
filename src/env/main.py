#!/usr/bin python3

import os

import dotenv

dotenv.load_dotenv()

print("PUBLIC_APP_TITLE:", os.environ.get("PUBLIC_APP_TITLE"))
