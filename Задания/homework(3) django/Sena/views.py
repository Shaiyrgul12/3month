def feedback_view(request):
    message = ""
    if request.method == "POST":
        
        message = "Спасибо за отзыв!"
    return render(request, "feedback.html", {"message": message})




def products_view(request):
    products = [
        {"name": "Телефон", "price": 10000},
        {"name": "Ноутбук", "price": 50000},
        {"name": "Наушники", "price": 2000}
    ]
    return render(request, "products.html", {"products": products})


def profile_view(request):
    username = "Иван"
    email = "ivan@example.com"
    is_active = True  
    return render(request, "profile.html", {
        "username": username,
        "email": email,
        "is_active": is_active
    })


def score_view(request):
    score = 85  
    return render(request, "score.html", {"score": score})

