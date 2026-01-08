from django.shortcuts import render
from django.http import HttpResponseRedirect
from .forms import TravelPreferencesForm

# Create your views here.
# travel/views.py

DESTINATIONS = [
    {
        "id": 1,
        "name": "Париж, Франция",
        "description": "Город любви, Эйфелева башня, Лувр.",
        "season": "весна",
        "budget": "high"
    },
    {
        "id": 2,
        "name": "Бали, Индонезия",
        "description": "Тропики, пляжи, йога и спа.",
        "season": "лето",
        "budget": "medium"
    },
    {
        "id": 3,
        "name": "Киото, Япония",
        "description": "Храмы, сакура, традиционная культура.",
        "season": "весна",
        "budget": "medium"
    }
    
]
def planner(request):
    current_theme = request.COOKIES.get('theme', 'light')
    current_lang = request.COOKIES.get('language', 'ru')
    current_budget = request.COOKIES.get('budget', 'any')

    if request.method == 'POST':
        form = TravelPreferencesForm(request.POST)
        if form.is_valid():
            response = HttpResponseRedirect('/')
            response.set_cookie('theme', form.cleaned_data['theme'], max_age=2592000)
            response.set_cookie('language', form.cleaned_data['language'], max_age=2592000)
            response.set_cookie('budget', form.cleaned_data['budget'], max_age=2592000)
            return response
    else:
        form = TravelPreferencesForm(initial={
            'theme': current_theme,
            'language': current_lang,
            'budget': current_budget
        })

    # Фильтрация по бюджету
    if current_budget == 'any':
        filtered = DESTINATIONS
    else:
        filtered = [d for d in DESTINATIONS if d['budget'] == current_budget]

    return render(request, 'travel/planner.html', {
        'form': form,
        'destinations': filtered,
        'theme': current_theme
    })