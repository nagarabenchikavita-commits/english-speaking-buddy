from django.shortcuts import render
from .forms import PracticeForm
from .logic import grammar_check

def practice_sentence(request):
    corrected = ''
    mistakes = 0

    if request.method == 'POST':
        form = PracticeForm(request.POST)
        if form.is_valid():
            sentence = form.cleaned_data['sentence']
            corrected, mistakes = grammar_check(sentence)
    else:
        form = PracticeForm()

    return render(request, 'practice/practice.html', {
        'form': form,
        'corrected': corrected,
        'mistakes': mistakes
    })
