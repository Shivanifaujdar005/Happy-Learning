from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, Enrollment, Lesson
from .forms import CourseForm, LessonForm

@login_required
def dashboard(request):
    user = request.user
    if user.is_instructor():
        courses = Course.objects.filter(instructor=user)
        enrollments = None
    else:
        enrollments = Enrollment.objects.filter(student=user).select_related('course')
        courses = None
    return render(request, 'dashboard/dashboard.html', {
        'courses': courses,
        'enrollments': enrollments,
    })

@login_required
def course_list(request):
    courses = Course.objects.all()
    enrolled_ids = []
    if request.user.is_student():
        enrolled_ids = Enrollment.objects.filter(student=request.user).values_list('course_id', flat=True)
    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'enrolled_ids': enrolled_ids,
    })

@login_required
def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    lessons = course.lessons.all()
    enrollment = None
    if request.user.is_student():
        enrollment = Enrollment.objects.filter(student=request.user, course=course).first()
    return render(request, 'courses/course_detail.html', {
        'course': course,
        'lessons': lessons,
        'enrollment': enrollment,
    })

@login_required
def enroll_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.user.is_student():
        Enrollment.objects.get_or_create(student=request.user, course=course)
        messages.success(request, f'Enrolled in "{course.title}" successfully!')
    return redirect('course_detail', pk=pk)

@login_required
def update_progress(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk, student=request.user)
    if request.method == 'POST':
        progress = int(request.POST.get('progress', 0))
        enrollment.progress = min(max(progress, 0), 100)
        enrollment.save()
        messages.success(request, 'Progress updated!')
    return redirect('dashboard')

@login_required
def create_course(request):
    if not request.user.is_instructor():
        return redirect('dashboard')
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.save()
            messages.success(request, 'Course created!')
            return redirect('course_detail', pk=course.pk)
    else:
        form = CourseForm()
    return render(request, 'courses/course_form.html', {'form': form, 'action': 'Create'})

@login_required
def add_lesson(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk, instructor=request.user)
    if request.method == 'POST':
        form = LessonForm(request.POST)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.course = course
            lesson.save()
            messages.success(request, 'Lesson added!')
            return redirect('course_detail', pk=course.pk)
    else:
        form = LessonForm()
    return render(request, 'courses/lesson_form.html', {'form': form, 'course': course})

@login_required
def delete_course(request, pk):
    course = get_object_or_404(Course, pk=pk, instructor=request.user)
    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted.')
        return redirect('dashboard')
    return render(request, 'courses/confirm_delete.html', {'course': course})
