import numpy as np
import flask
from flask import Flask,render_template,request
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle
import warnings
warnings.filterwarnings("ignore")
with open("mlr.pkl","rb") as r:
    reg=pickle.load(r)

app=Flask(__name__)

@app.route("/")
def main_page():
    return render_template("index.html")
@app.route("/predict",methods=["GET","POST"])
def fun3 ():
    a = [i for i in request.form.values()]
    c=a[-1]
    date=str(a[0]).split("/")
    day=float(date[0])
    month=float(date[1])
    year=float(date[2].split(" ")[0])
    a=[float(x) for x in a[1:-1]]
    g={'Shoreline': 0,
     'Seattle': 1,
     'Kent': 2,
     'Bellevue': 3,
     'Redmond': 4,
     'Maple Valley': 5,
     'North Bend': 6,
     'Lake Forest Park': 7,
     'Sammamish': 8,
     'Auburn': 9,
     'Des Moines': 10,
     'Bothell': 11,
     'Federal Way': 12,
     'Kirkland': 13,
     'Issaquah': 14,
     'Woodinville': 15,
     'Normandy Park': 16,
     'Fall City': 17,
     'Renton': 18,
     'Carnation': 19,
     'Snoqualmie': 20,
     'Duvall': 21,
     'Burien': 22,
     'Covington': 23,
     'Inglewood-Finn Hill': 24,
     'Kenmore': 25,
     'Newcastle': 26,
     'Mercer Island': 27,
     'Black Diamond': 28,
     'Ravensdale': 29,
     'Clyde Hill': 30,
     'Algona': 31,
     'Skykomish': 32,
     'Tukwila': 33,
     'Vashon': 34,
     'Yarrow Point': 35,
     'SeaTac': 36,
     'Medina': 37,
     'Enumclaw': 38,
     'Snoqualmie Pass': 39,
     'Pacific': 40,
     'Beaux Arts Village': 41,
     'Preston': 42,
     'Milton': 43}
    a.append(g[c])
    a.append(day)
    a.append(month)
    a.append(year)
    f = np.array([a])
    sol = reg.predict(f)[0]
    if sol>0:
        return render_template("index.html", prediction=sol)
    else:
        return render_template("index.html", prediction=0)

if __name__=="__main__":
    app.run(debug=True)