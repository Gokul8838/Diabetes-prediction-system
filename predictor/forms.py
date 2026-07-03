from django import forms 

class DiabetesForm (forms.Form):
    pregencies=forms.FloatField()
    glucose=forms.FloatField()
    bloodpressure=forms.FloatField()
    skinthickness=forms.FloatField()
    insulin=forms.FloatField()
    bmi=forms.FloatField()
    diabetespedigree=forms.FloatField()
    age=forms.FloatField()
    