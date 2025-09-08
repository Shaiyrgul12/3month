from django.shortcuts import render

def index_view(request):
    user = request.user
    if user.is_authenticated:
        greeting = f"Привет, {user.username}!"
    else:
        greeting = "Добро пожаловать, гость!"
    return render(request, "index.html", {"greeting": greeting})
