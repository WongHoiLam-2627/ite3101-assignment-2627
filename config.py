import os

# 1. Change the API_KEY and STUDENT_ID to your own.
# 2. You must change service_account_key.json to the root of the project!
API_KEY = "AIzaSyAX97obFWHPy3vYNAGl7Sks7m9JqNlIqoE"
STUDENT_ID = "260044637" \
    if os.environ.get('STUDENT_ID') is None else os.environ.get('STUDENT_ID')

API_ENDPOINT = 'https://gateway-7cyi7dui.ue.gateway.dev/'
LOCATIONS = "asia-east2"
