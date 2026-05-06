import numpy as np # for the graph
import matplotlib.pyplot as plt # for the graph
from pyscript import document

days = np.array(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])

absences = np.array([0, 0, 0, 0, 0])


from pyscript import display, document

def show_graph():
    plt.close()

    plt.figure(figsize=(6,4))
    plt.plot(days, absences, marker="o")

    plt.title("Weekly Attendance (Absences)")
    plt.xlabel("Days")
    plt.ylabel("Absences")
    plt.grid(True)

    output_div = document.getElementById("output")
    output_div.innerHTML = ""   

    display(plt, target="output") 


def add_data(*args):
    day = document.getElementById("day").value
    value = document.getElementById("absences").value

    if value == "":
        value = 0
    else:
        value = int(value)

    index = list(days).index(day)
    absences[index] = value

    show_graph()

show_graph()