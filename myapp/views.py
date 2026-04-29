from django.shortcuts import render, redirect
from .models import Student

# READ (Display all)
def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})

# CREATE
def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        marks = request.POST.get('marks')
        Student.objects.create(name=name, email=email, marks=marks)
        return redirect('/')
    return render(request, 'add.html')

# UPDATE
def update_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.marks = request.POST.get('marks')
        student.save()
        return redirect('/')
    return render(request, 'update.html', {'student': student})

# DELETE
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')

#view
def view_student(request, id):
    student = Student.objects.get(id=id)
    return render(request, 'view.html', {'student': student})