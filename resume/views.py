from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import ResumeUploadForm
from .models import Resume
from skills.models import Skill, UserSkill


@login_required
def upload_resume(request):
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()

            # Try to extract text using PyMuPDF (fitz)
            extracted = ''
            try:
                import fitz
                doc = fitz.open(resume.file.path)
                pages = []
                for p in doc:
                    pages.append(p.get_text())
                extracted = "\n".join(pages)
            except Exception:
                # PyMuPDF not available or extraction failed
                extracted = ''

            resume.extracted_text = extracted
            resume.save()

            # basic keyword matcher against Skills
            if extracted:
                text_lower = extracted.lower()
                keywords = ['python','django','sql','docker','aws','rest','git','javascript','html','css','machine learning']
                found = set()
                for kw in keywords:
                    if kw in text_lower:
                        name = kw.title()
                        skill, _ = Skill.objects.get_or_create(name=name)
                        found.add(skill)
                        # create or update user skill
                        us, created = UserSkill.objects.get_or_create(user=request.user, skill=skill, defaults={'proficiency':70,'source':'resume'})
                        if not created:
                            us.proficiency = max(us.proficiency, 70)
                            us.save()

                messages.success(request, f'Resume uploaded. Detected skills: {", ".join([s.name for s in found])}')
            else:
                messages.info(request, 'Resume uploaded but automatic text extraction not available (install PyMuPDF for PDF parsing).')

            return redirect('resume_upload')
    else:
        form = ResumeUploadForm()
    return render(request, 'resume/upload.html', {'form': form})
