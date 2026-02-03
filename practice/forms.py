from django import forms

class PracticeForm(forms.Form):
    sentence = forms.CharField(
        widget=forms.Textarea(attrs={'rows':3, 'cols':50}),
        label='Type your sentence'
    )
