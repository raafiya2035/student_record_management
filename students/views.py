from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from students.forms import StudentForm
from students.models import Student


def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.all().order_by("roll_number")
    if query:
        students = students.filter(
            Q(student_name__icontains=query) | Q(roll_number__icontains=query)
        )

    return render(
        request,
        "students/student_list.html",
        {
            "students": students,
            "total_students": Student.objects.count(),
            "q": query,
        },
    )
    


def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully.")
            return redirect("student_list")
        messages.error(request, "Please correct the errors below.")
    else:
        form = StudentForm()

    return render(request, "students/student_form.html", {"form": form})


def edit_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully.")
            return redirect("student_list")
        messages.error(request, "Please correct the errors below.")
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "students/student_form.html",
        {"form": form, "student": student},
    )


@require_http_methods(["GET", "POST"])
def delete_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("student_list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student},
    )

