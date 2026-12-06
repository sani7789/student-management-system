from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from .models import Student

def student_add(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            age=request.POST.get('age'),
            department=request.POST.get('department')
        )
        return redirect('student_list')

    return render(request, 'home/student_add.html')


def student_list(request):

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        department = request.POST.get('department')

        Student.objects.create(
            name=name,
            email=email,
            age=age,
            department=department
        )

        return redirect('student_list')

    students = Student.objects.all()

    return render(request, 'home/student_list.html', {
        'students': students
    })

def student_edit(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.department = request.POST.get('department')

        student.save()

        return redirect('student_list')

    return render(request, 'home/student_edit.html', {
        'student': student
    })
def student_delete(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.delete()
        return redirect('student_list')

    return redirect('student_list')