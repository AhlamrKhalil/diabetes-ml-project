from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, accuracy_score
import pandas as pd


class MyDecisionTreeDiabetes:

    def __init__(self):
        self.df = pd.read_csv("diabetes.csv")
        self.X = self.df.drop("Outcome", axis=1)
        self.y = self.df["Outcome"]

        self.seedValue = 1

        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.tree = None
        self.y_hat = None

    def updateSeed(self, newValue):
        self.seedValue = newValue

    def trainData(self):
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X, self.y,
            test_size=0.25,
            random_state=self.seedValue,
            stratify=self.y
        )
        self.tree = DecisionTreeClassifier()
        self.tree.fit(self.X_train, self.y_train)

    def testData(self):
        self.y_hat = self.tree.predict(self.X_test)
        acc = accuracy_score(self.y_test, self.y_hat)
        cm = confusion_matrix(self.y_test, self.y_hat)
        return cm, acc

    def makePrediction(
        self,
        Pregnancies,
        Glucose,
        BloodPressure,
        SkinThickness,
        Insulin,
        BMI,
        DiabetesPedigreeFunction,
        Age
    ):
        new_row = [[
            Pregnancies,
            Glucose,
            BloodPressure,
            SkinThickness,
            Insulin,
            BMI,
            DiabetesPedigreeFunction,
            Age
        ]]
        df2 = pd.DataFrame(new_row, columns=[
            "Pregnancies",
            "Glucose",
            "BloodPressure",
            "SkinThickness",
            "Insulin",
            "BMI",
            "DiabetesPedigreeFunction",
            "Age"
        ])
        result = self.tree.predict(df2)
        return result[0]

    def readCategories(self):
        result = ""
        index = 0
        for cat in sorted(set(self.y)):
            if index > 0:
                result += " / "
            if cat == 0:
                result += "No Diabetes"
            if cat == 1:
                result += "Diabetes"
            index += 1
        return result
