from django.shortcuts import render, get_object_or_404
from .models import TeacherProfile

def teacher_list(request):
    teachers = TeacherProfile.objects.select_related('user').all()
    
    # Filter by language
    language = request.GET.get('language')
    if language:
        teachers = teachers.filter(languages__icontains=language)
    
    # Filter by skill
    skill = request.GET.get('skill')
    if skill == 'speaking':
        teachers = teachers.filter(can_teach_speaking=True)
    elif skill == 'writing':
        teachers = teachers.filter(can_teach_writing=True)

    return render(request, 'teachers/teacher_list.html', {'teachers': teachers})

def teacher_detail(request, pk):
    teacher = get_object_or_404(TeacherProfile, pk=pk)
    return render(request, 'teachers/teacher_detail.html', {'teacher': teacher})
