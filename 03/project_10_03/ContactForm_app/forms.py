from django import forms

class ContactForm(forms.Form):
    email = forms.EmailField(label="eMail")
    message = forms.CharField(label="Wiadomość", min_length=20)
