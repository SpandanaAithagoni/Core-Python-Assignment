def search_by_disease(p, disease):
    result = []
    for patient in p:
        if patient["Disease"] == disease:
            result.append(patient["Name"])
    return result

p= [
    {"Name": "Alice", "Age": 30, "Disease": "Flu"},
    {"Name": "Bob", "Age": 45, "Disease": "Diabetes"},
    {"Name": "Charlie", "Age": 35, "Disease": "Flu"}
]

search = "Flu"
matched = search_by_disease(p, search)
print("Patients with", search + ":", matched)
