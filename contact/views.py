from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject', '')
        # Prevent email header injection by removing newlines from subject
        subject = "".join(subject.splitlines())
        email = request.POST.get('email', '')
        message = request.POST.get('message', '')

        full_message = f"Message from: {email}\n\n{message}"
        recipient = getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com')

        send_mail(
            subject,
            full_message,
            settings.EMAIL_HOST_USER,
            [recipient],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')