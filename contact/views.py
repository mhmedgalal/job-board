from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Prevent Open Mail Relay: send to site admin, include user email in message
        full_message = f"From: {email}\n\n{message}"
        recipient = getattr(settings, 'DEFAULT_FROM_EMAIL', settings.EMAIL_HOST_USER)

        send_mail(
            subject,
            full_message,
            recipient,
            [recipient],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')