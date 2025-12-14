from django import forms

class PersonForm(forms.Form):
  name = forms.CharField(max_length=100, required=True, label='Your name here...')
  age = forms.CharField(max_length=100, required=False, label='Your age here...')
  job = forms.CharField(max_length=100, required=False, label='Your job here...')