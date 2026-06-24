from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Format the message to include the sender's email
        full_message = f"From: {email}\n\nMessage:\n{message}"

        # 🛡️ Security Fix: Prevent Open Mail Relay
        # Do not use user-provided email in recipient_list
        # Send to DEFAULT_FROM_EMAIL to alert admin, not to an arbitrary address
        recipient = getattr(settings, 'DEFAULT_FROM_EMAIL', 'admin@example.com')

        send_mail(
            subject,
            full_message,
            settings.EMAIL_HOST_USER,
            [recipient],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')