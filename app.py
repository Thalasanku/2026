import requests

response = requests.get("https://github.com")
print("GitHub API Status Code:", response.status_code)
