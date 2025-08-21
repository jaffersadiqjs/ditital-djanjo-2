from django.shortcuts import render

def business_card(request):
    user_data = {
        'name': 'John Doe',
        'title': 'Full Stack Developer',
        'email': 'john.doe@example.com',
        'phone': '+91 9876543210',
        'website': 'https://johndoe.dev',
        'linkedin': 'https://linkedin.com/in/johndoe',
        'github': 'https://github.com/johndoe'
    }
    return render(request, 'card.html', user_data)
