from django import forms
from .models import Perfil

class AvatarForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['avatar']
        widgets = {
            'avatar': forms.RadioSelect(choices=Perfil._meta.get_field('avatar').choices)
        }
