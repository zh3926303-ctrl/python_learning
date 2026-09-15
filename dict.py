
mybike = {
    "name":"Ducati",
    "model":2026,
    "type":"V4",
    "release": True
}

print(mybike)


programming = {
    "description": "software engineering",
    "icon code":"developer_program",
    "id" : "ee558dfd-aa55-4a71-8c3e-46dcaf0c1863",
    "name" : "Professional Software Developer Program",
    "popular " : False,
    "recommended_age":"16-45 Years"
}

print(programming)


bikename = mybike["name"]
print(bikename)

program = programming["description"]
print(program)


mybike.update({"model":2025})
print (mybike.update)

mybike.update({"colour":"red"})
print (mybike.update)

mybike.pop("model")
print(mybike.pop)
