from tkinter import *
from MyDecTreeDiabetes import MyDecisionTreeDiabetes

window = Tk()
window.geometry("900x520")
window.title("Diabetes Prediction System")
window.configure(bg="lightgrey")

model = MyDecisionTreeDiabetes()


def trainData():
    seed_value = int(seedVar.get())
    model.updateSeed(seed_value)
    model.trainData()
    resultBanner.configure(text="Model trained", bg="#d9ead3")


def testData():
    cm, acc = model.testData()
    outputBox.delete("1.0", END)
    outputBox.insert(END, "Classes: " + model.readCategories() + "\n\n")
    outputBox.insert(END, "Confusion matrix:\n" + str(cm) + "\n\n")
    outputBox.insert(END, "Accuracy: " + str(int(acc * 100)) + "%")
    resultBanner.configure(text="Evaluation complete", bg="#cfe2f3")


def makeNewPrediction():
    preg = int(entryPreg.get())
    glc = int(entryGlucose.get())
    bp = int(entryBP.get())
    skin = int(entrySkin.get())
    ins = int(entryInsulin.get())
    bmi = float(entryBMI.get())
    dpf = float(entryDPF.get())
    age = int(entryAge.get())

    pred = model.makePrediction(preg, glc, bp, skin, ins, bmi, dpf, age)

    if pred == 1:
        resultBanner.configure(text="Prediction: DIABETES", bg="#f4cccc")
    else:
        resultBanner.configure(text="Prediction: NO DIABETES", bg="#d9ead3")


def clearInputs():
    entryPreg.delete(0, END)
    entryGlucose.delete(0, END)
    entryBP.delete(0, END)
    entrySkin.delete(0, END)
    entryInsulin.delete(0, END)
    entryBMI.delete(0, END)
    entryDPF.delete(0, END)
    entryAge.delete(0, END)
    resultBanner.configure(text="", bg="lightgrey")


title = Label(window, text="Diabetes Prediction System",
              font=("Arial", 18, "bold"),
              bg="lightgrey", fg="#0b5394")
title.place(x=290, y=15)

leftFrame = Frame(window, bg="white")
leftFrame.place(x=30, y=70, width=380, height=360)

rightFrame = Frame(window, bg="white")
rightFrame.place(x=470, y=70, width=380, height=360)

resultBanner = Label(window, text="",
                     font=("Arial", 14, "bold"),
                     bg="lightgrey", fg="black")
resultBanner.place(x=200, y=450, width=500, height=40)

seedLabel = Label(leftFrame, text="Seed value:",
                  font=("Arial", 11), bg="white")
seedLabel.place(x=20, y=20)

seedVar = StringVar(value="1")
seedMenu = OptionMenu(leftFrame, seedVar, "1", "2", "3", "4", "5")
seedMenu.place(x=130, y=15)

trainBtn = Button(leftFrame, text="Train model",
                  font=("Arial", 11, "bold"),
                  bg="#9fc5e8", fg="black",
                  command=trainData)
trainBtn.place(x=20, y=70, width=140, height=35)

testBtn = Button(leftFrame, text="Test model",
                 font=("Arial", 11, "bold"),
                 bg="#9fc5e8", fg="black",
                 command=testData)
testBtn.place(x=200, y=70, width=140, height=35)

outputLabel = Label(leftFrame, text="Model output:",
                    font=("Arial", 11, "bold"), bg="white")
outputLabel.place(x=20, y=130)

outputBox = Text(leftFrame, width=44, height=9, font=("Arial", 10))
outputBox.place(x=20, y=160)

rightFrame.columnconfigure(0, weight=1)
rightFrame.columnconfigure(1, weight=1)

labelPreg = Label(rightFrame, text="Pregnancies:",
                  font=("Arial", 11), bg="white")
labelPreg.grid(row=0, column=0, sticky="w", padx=15, pady=5)
entryPreg = Entry(rightFrame, width=15, font=("Arial", 11))
entryPreg.grid(row=0, column=1, sticky="w", padx=5, pady=5)

labelGlucose = Label(rightFrame, text="Glucose:",
                     font=("Arial", 11), bg="white")
labelGlucose.grid(row=1, column=0, sticky="w", padx=15, pady=5)
entryGlucose = Entry(rightFrame, width=15, font=("Arial", 11))
entryGlucose.grid(row=1, column=1, sticky="w", padx=5, pady=5)

labelBP = Label(rightFrame, text="Blood pressure:",
                font=("Arial", 11), bg="white")
labelBP.grid(row=2, column=0, sticky="w", padx=15, pady=5)
entryBP = Entry(rightFrame, width=15, font=("Arial", 11))
entryBP.grid(row=2, column=1, sticky="w", padx=5, pady=5)

labelSkin = Label(rightFrame, text="Skin thickness:",
                  font=("Arial", 11), bg="white")
labelSkin.grid(row=3, column=0, sticky="w", padx=15, pady=5)
entrySkin = Entry(rightFrame, width=15, font=("Arial", 11))
entrySkin.grid(row=3, column=1, sticky="w", padx=5, pady=5)

labelIns = Label(rightFrame, text="Insulin:",
                 font=("Arial", 11), bg="white")
labelIns.grid(row=4, column=0, sticky="w", padx=15, pady=5)
entryInsulin = Entry(rightFrame, width=15, font=("Arial", 11))
entryInsulin.grid(row=4, column=1, sticky="w", padx=5, pady=5)

labelBMI = Label(rightFrame, text="BMI:",
                 font=("Arial", 11), bg="white")
labelBMI.grid(row=5, column=0, sticky="w", padx=15, pady=5)
entryBMI = Entry(rightFrame, width=15, font=("Arial", 11))
entryBMI.grid(row=5, column=1, sticky="w", padx=5, pady=5)

labelDPF = Label(rightFrame, text="Pedigree:",
                 font=("Arial", 11), bg="white")
labelDPF.grid(row=6, column=0, sticky="w", padx=15, pady=5)
entryDPF = Entry(rightFrame, width=15, font=("Arial", 11))
entryDPF.grid(row=6, column=1, sticky="w", padx=5, pady=5)

labelAge = Label(rightFrame, text="Age:",
                 font=("Arial", 11), bg="white")
labelAge.grid(row=7, column=0, sticky="w", padx=15, pady=5)
entryAge = Entry(rightFrame, width=15, font=("Arial", 11))
entryAge.grid(row=7, column=1, sticky="w", padx=5, pady=5)

predictBtn = Button(rightFrame, text="Run prediction",
                    font=("Arial", 11, "bold"),
                    bg="#ffe599", fg="black",
                    command=makeNewPrediction)
predictBtn.grid(row=8, column=0, padx=15, pady=15, sticky="we")

clearBtn = Button(rightFrame, text="Clear",
                  font=("Arial", 11, "bold"),
                  bg="#f2f2f2", fg="black",
                  command=clearInputs)
clearBtn.grid(row=8, column=1, padx=5, pady=15, sticky="we")

window.mainloop()
