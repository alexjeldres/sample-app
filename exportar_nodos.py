import json

nodos = [
    {"nombre": "Nodo1", "pais": "Chile", "tipo": "Router"},
    {"nombre": "Nodo2", "pais": "Argentina", "tipo": "Switch"},
    {"nombre": "Nodo3", "pais": "Brasil", "tipo": "Firewall"}
]

with open("nodos.json", "w") as archivo:
    json.dump(nodos, archivo, indent=4)
print("nodos.json creado.")

