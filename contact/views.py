from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Security Fix: Prevent Open Mail Relay
        full_message = f"Message from: {email}\n\n{message}"
        recipient = getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com')
        sender = getattr(settings, 'EMAIL_HOST_USER', recipient) or recipient

        send_mail(
            subject,
            full_message,
            sender,
            [recipient],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')