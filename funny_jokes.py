import json
import urllib.request


url= "https://official-joke-api.appspot.com/random_joke"
response = urllib.request.urlopen(url)
date = json.loads(response.read().decode())

print(date["setup"])
print("..." + date["punchline"])