from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject', 'No Subject')
        email = request.POST.get('email', 'No Email Provided')
        message = request.POST.get('message', '')

        full_message = f"From: {email}\n\n{message}"
        recipient = settings.EMAIL_HOST_USER if settings.EMAIL_HOST_USER else settings.DEFAULT_FROM_EMAIL

        send_mail(
            subject,
            full_message,
            settings.DEFAULT_FROM_EMAIL,
            [recipient],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')