from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def profile(request):
    # return HttpResponse("This is the student profile page.")

    user = {
        'name': 'Rahim',
        'age': 40,
    }
    marks = [
        {
            "id": 1,
            "subject": "Math",
            "marks": 65
        },
        {
            "id": 2,
            "subject": "Science",
            "marks": 75
        },
        {
            "id": 3,        
            "subject": "English",
            "marks": 85
        },
    ]
    
    return render(request, 'students/index.html', {'marks': marks, 'user': user})

def home(request):
    return HttpResponse("This is the student home page.")


