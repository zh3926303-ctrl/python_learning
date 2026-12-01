class ProgramModel:
    def __init__(self,description,icon_code,id,name,popular,recommended_age,tools):
        self.description = description
        self.icon_code = icon_code
        self.id = id
        self.name = name
        self.popular = popular
        self.recommended_age = recommended_age
        self.tools = tools

class ProgramlistModel:
    def __init__(self):
        self.programlist = []

    def addnewprogram(self,program:ProgramModel):
        self.programlist.append(program)

developerprograminstance = ProgramModel( 
"Learn industry-level software development skills, build real-world projects, and prepare for a professional developer career",
"B",
"C",
"D",
False,
"E",
[]
)

softwareprograminstance = ProgramModel("G","H","I","J",True,"",[])

plModel = ProgramlistModel()
plModel.addnewprogram(developerprograminstance)
plModel.addnewprogram(softwareprograminstance)