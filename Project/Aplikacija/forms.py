#* Marko Dasic 2022/0731

from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import *


# register form
class MyUserCreationForm(UserCreationForm):
    gender = forms.ChoiceField(choices=((True, 'Male'), (False, 'Female')), widget=forms.RadioSelect)
    hobbies = forms.ModelMultipleChoiceField(queryset=Hobby.objects.all(), widget=forms.CheckboxSelectMultiple)

    hobbies.label_from_instance = lambda obj: f"{obj.name} - {obj.description}"

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'gender', 'first_name', 'last_name', 'age', 'city', 'state', 'picture', 'bio', 'hobbies']

# rating forms
class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['rating', 'description']

# update user data form
class UpdateUserForm(forms.ModelForm):
    gender = forms.ChoiceField(choices=((True, 'Male'), (False, 'Female')), widget=forms.RadioSelect, required=False)
    hobbies = forms.ModelMultipleChoiceField(queryset=Hobby.objects.all(), widget=forms.CheckboxSelectMultiple, required=False)

    hobbies.label_from_instance = lambda obj: f"{obj.name} - {obj.description}"

    class Meta:
        model = User
        fields = ['username', 'email', 'gender', 'first_name', 'last_name', 'age', 'city', 'state', 'picture', 'bio', 'hobbies']

    def __init__(self, *args, **kwargs):
        super(UpdateUserForm, self).__init__(*args, **kwargs)
        # Set fields as optional or required as needed
        self.fields['username'].required = False
        self.fields['gender'].required = False
        self.fields['hobbies'].required = False
        self.fields['first_name'].required = False
        self.fields['last_name'].required = False
        self.fields['age'].required = False
        self.fields['city'].required = False
        self.fields['state'].required = False
        self.fields['picture'].required = False
        self.fields['bio'].required = False




# Report
class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['reason']






class HobbyForm(forms.ModelForm):
    class Meta:
        model = Hobby
        fields = ['idhobby', 'name', 'description']
