import os 
import joblib
import numpy as np

from django.shortcuts import render
from . forms import DiabetesForm

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR,"models","diabetes_model.pkl")
model_path1 = os.path.join(BASE_DIR,"models","scaler.pkl")
model = joblib.load(model_path)
scaler = joblib.load(model_path1)


def predict(request):
    result= None
    if request.method=="POST":
        form = DiabetesForm(request.POST)
        if form.is_valid():
            pregencies=form.cleaned_data['pregencies']
            glucose=form.cleaned_data['glucose']
            bloodpressure=form.cleaned_data['bloodpressure']
            skinthickness=form.cleaned_data['skinthickness']
            insulin=form.cleaned_data['insulin']
            bmi=form.cleaned_data['bmi']
            diabetespedigree=form.cleaned_data['diabetespedigree']
            age=form.cleaned_data['age']

            features= np.array ([[pregencies,glucose,bloodpressure,skinthickness,
            insulin,bmi,diabetespedigree,age]]).reshape(1,-1)
            features=scaler.transform(features)
            prediction=model.predict(features)
            if prediction[0]==1:
                result="Diabetic"
            else:
                result="Not Diabetic"

    else:
        form=DiabetesForm()
    return render (request,"predict.html",{"form":form,"result":result})