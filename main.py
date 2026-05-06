from pyscript import document


class Classmate:
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

    def introduce(self):
        return f"Hello! My name is {self.name} from {self.section}. My favorite subject is {self.subject}."


classmates = [
    Classmate("Faith", "10 Emerald", "History"),
    Classmate("Sam", "10 Emerald", "Math"),
    Classmate("Pia", "10 Ruby", "PE"),
    Classmate("Zia", "10 Emerald", "Math"),
    Classmate("Eli", "10 Ruby", "VE"),
    Classmate("Sheena", "10 Ruby", "Music"),
    Classmate("Lex", "10 Emerald", "CAT"),
    Classmate("Mertina", "10 Emerald", "English"),
    Classmate("Venice", "10 Emerald", "Robotics")
]


def display():
    output = ""
    for c in classmates:
        output += f"<p>{c.introduce()}</p>"
    
    document.getElementById("output").innerHTML = output


def add_classmate(*args):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    classmates.append(Classmate(name, section, subject))
    display()


display()