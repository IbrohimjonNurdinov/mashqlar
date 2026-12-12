import json


kontaktlar = [
    {"ism": "Ali", "nomer": 911660624},
    {"ism": "Vali", "nomer": 951660624}
]

with open("kontaktlar.json", "w") as f:   # faylni yozishga ochamiz
    json.dump(kontaktlar, f) 

with open("kontaktlar.json", "r") as f:
    data = json.load(f)

for m in data:
    print(m["ism"])