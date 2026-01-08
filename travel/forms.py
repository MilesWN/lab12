# travel/forms.py
from django import forms

class TravelPreferencesForm(forms.Form):
    THEME_CHOICES = [('light', 'Светлая'), ('dark', 'Тёмная')]
    LANGUAGE_CHOICES = [('ru', 'Русский'), ('en', 'English')]
    BUDGET_CHOICES = [
        ('any', 'Любой'),
        ('low', 'Низкий'),
        ('medium', 'Средний'),
        ('high', 'Высокий')
    ]
    
    theme = forms.ChoiceField(choices=THEME_CHOICES, widget=forms.RadioSelect)
    language = forms.ChoiceField(choices=LANGUAGE_CHOICES, widget=forms.Select)
    budget = forms.ChoiceField(choices=BUDGET_CHOICES, widget=forms.Select)