from django import forms


from user_profile.models import Profile


class ProfileBaseForm(forms.ModelForm):
    class Meta:
        model = Profile
        exclude = ('bio',)

class ProfileCreateForm(ProfileBaseForm):
    ...

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = '__all__'

class ProfileDeleteForm(ProfileBaseForm):
    ...