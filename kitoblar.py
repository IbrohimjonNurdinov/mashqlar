import json

kitoblar = [
    {"nomi":"Otamdan qolgan dalalar", "muallif": "Togʻay Murod"},
    {"nomi":"Atom odatlar", "muallif": "Jeyms Klir"}
]

with open("kitoblar.json", "w") as f:
    json.dump(kitoblar,f)

with open("kitoblar.json","r") as f:
    data = json.load(f)

for m in data:
    print(m["nomi"], "-",m["muallif"])