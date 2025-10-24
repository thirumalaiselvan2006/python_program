class Technicalskills:
    def code(self):
        print("Writes code.")
class Communicationskills:
    def present(self):
        print("Gives Presentation.")
class Techlead(Technicalskills,Communicationskills):
    def lead_team(self):
        print("Leads the tech team.")

lead=Techlead()
lead.code()      #From Technicalskills
lead.present()   #From Communicationskills
lead.lead_team() #Own Method
