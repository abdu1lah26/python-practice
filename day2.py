import requests
import json

response = requests.get("https://api.agify.io?name=amir")
data = response.json()

print(data["age"])

with open("data.json", 'r') as f:
    data = json.load(f)

for student in data["students"]:
    if student["marks"] >= 70:
        print(student["name"], "scored", student["marks"], "- Passed")   
    else: 
        print(student["name"], "scored", student["marks"], "- Failed")   

class AgePredictor:
    def __init__(self, name):
        self.name = name

    def get_age_prediction(self):
        response = requests.get(f"https://api.agify.io?name={self.name}")
        data = response.json()
        return data["age"]

names = ["Abdullah", "Adil", "Aman", "Aron"]

for name in names:
    wc = AgePredictor(name)
    print(f"Predicted age for {name} : ", wc.get_age_prediction())
