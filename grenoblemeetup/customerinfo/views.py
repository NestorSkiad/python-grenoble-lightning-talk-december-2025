from django.http import HttpResponse
from django.utils.safestring import mark_safe

from .models import UserInfo
from django.shortcuts import render
from datetime import date


def index(request):
    users = UserInfo.objects.all()
    context = {'user_list': users}
    return render(request, 'customerinfo/index.html', context)


def proper_capitalisation(request):
    users = UserInfo.objects.all()

    for u in users:
        u.first_name = u.first_name.capitalize()
        u.last_name = u.last_name.capitalize()

    context = {'user_list': users}
    return render(request, 'customerinfo/index.html', context)


def young(request):
    users = UserInfo.objects.all()

    young_first_names = []
    for u in users:
        if u.birth_date > date(1920, 1, 1):
            young_first_names.append(u.first_name)

    context = {'user_list': users, 'young_list': young_first_names}
    return render(request, 'customerinfo/index.html', context)


def fast(request):
    users = UserInfo.objects.all()

    user_lines = map(lambda u: f"<li> {str(u)} </li>", users)

    context = {'prepared_html': mark_safe("".join(user_lines))}
    return render(request, 'customerinfo/index_fast.html', context)


def fast_shame(request):
    users = UserInfo.objects.all()

    user_lines = map(lambda u: f"<li> {str(u)} </li>", users)

    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Fast And Shameful</title>
</head>
<body>
<ul>
{ "".join(user_lines) }
</ul>
</body>
</html>
    """
    return HttpResponse(html)


