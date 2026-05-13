from django.shortcuts import render
from .services.pdf_service import extract_text_from_pdf
from .services.ai_service import analyze_resume


def upload_resume(request):

    extracted_text = None
    ai_result = None

    if request.method == 'POST':

        uploaded_file = request.FILES.get('resume_file')

        if uploaded_file:

            extracted_text = extract_text_from_pdf(uploaded_file)

            ai_result = analyze_resume(extracted_text)

    return render(request, 'upload.html', {
        'extracted_text': extracted_text,
        'ai_result': ai_result
    })