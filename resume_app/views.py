from django.shortcuts import render
def resume(request):

    resume_data = {
        'name': 'Misty Manoj',
        'age': '21',
        'gender': 'female',
        'email': 'mistymnj@gmail.com',
        'title': 'AI & Full Stack Developer',

        'summary': 'BCA with Artificial Intelligence background, with skills in Python, Django, React and full-stack development.',

        'skills': [
            'Python',
            'Django',
            'HTML',
            'CSS',
            'JavaScript',
            'React',
            'SQL',
            '.NET',
        ],

        'education': {
            'degree': 'BCA with Artificial Intelligence',
            'university': 'Mangalore University',
            'year': '2023 - 2026',
            'cgpa': '8.9/10',
        },

        'projects': [
            'Pharmacy Inventory and Expiry Tracking System',
            'AI Expense Tracker',
            'Bank Account Management System',
            'AI Trip Planner',
        ],
    }

    return render(request, 'resume_app/resume.html', {
        'resume': resume_data
    })
