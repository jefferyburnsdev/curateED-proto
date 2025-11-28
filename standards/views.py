from django.shortcuts import render, get_object_or_404
from .models import Header

def standard_list(request):
    standards = Header.objects.all()
    return render(request, 'standards/list.html', {'standards': standards})

def standard_detail(request, id):
    standard = get_object_or_404(Header, id=id)
    return render(request, 'standards/detail.html', {'standard': standard})

