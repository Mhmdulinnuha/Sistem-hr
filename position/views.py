from django.shortcuts import render
from django.http import HttpResponse

def position_list(request):
    return HttpResponse("Halaman Daftar Position")
