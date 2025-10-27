from django.shortcuts import render
from django.http import HttpResponse

def employeeleave_list(request):
    return HttpResponse("Halaman Daftar Employee leave")
