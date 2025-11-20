from django import forms
from .models import Opinion

class OpinionForm(forms.ModelForm):
    opinion_producto = forms.TypedChoiceField(
        label='¿Recomienda este producto?',
        choices=[(True, 'Lo recomienda'), (False, 'No lo recomienda')],
        widget=forms.RadioSelect,
        
    )


    class Meta:
        model = Opinion
        fields = '__all__'

