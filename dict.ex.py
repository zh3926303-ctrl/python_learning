
bikename = {
    "name":"BMW",
    "model":"2018",
    "release":True
}
print(bikename)

bikename.update({"model":"2020"})
print(bikename.update)

bikename.update({"colour":"red"})
print(bikename.update)

bikename.pop("model")
print(bikename.pop)