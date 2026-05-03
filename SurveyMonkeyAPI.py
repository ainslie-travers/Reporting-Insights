import requests

TOKEN = "MKGIdImxFYBgyHKOyrFs-IX66smDvrHj7RT.9TMAy7SPxAADRVWEGmICEaCZ.xa1zW8eMAxmqcl-WOjC4tHrtVUEzJytsI0CYWe7.tQCBhistmZ9Vy1DxP0EmnJzNPvm"
headers = {"Authorization": f"Bearer {TOKEN}"}

response = requests.get("https://api.surveymonkey.com/v3/surveys", headers=headers)
print(response.json())