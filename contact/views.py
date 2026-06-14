from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # 🛡️ Sentinel: Fix Open Mail Relay Vulnerability
        # Ensure the contact form sends the message TO the site admin, not TO the user-provided email.
        # Otherwise, attackers can use the contact form to send spam emails to anyone.
        full_message = f"Message from {email}:\n\n{message}"
        to_email = settings.EMAIL_HOST_USER if hasattr(settings, 'EMAIL_HOST_USER') and settings.EMAIL_HOST_USER else settings.DEFAULT_FROM_EMAIL

        send_mail(
            subject,
            full_message,
            settings.DEFAULT_FROM_EMAIL,
            [to_email],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')