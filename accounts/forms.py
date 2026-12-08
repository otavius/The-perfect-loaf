from django import forms 

class SignupForm(forms.Form):
    name = forms.CharField(max_length=150)
    phone = forms.CharField(max_length=30, required=False)

    def signup(self, request, user):
        user.name = self.cleaned_data["name"]
        user.phone = self.cleaned_data["phone"]
        user.save()