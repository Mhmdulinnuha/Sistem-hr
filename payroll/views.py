from django.shortcuts import render
from django.http import HttpResponse

def payroll_list(request):
    return HttpResponse("Halaman Daftar Payroll")
