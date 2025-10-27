from django.shortcuts import render
from django.http import HttpResponse

def leave_list(request):
    return HttpResponse("Halaman Daftar Leave")
