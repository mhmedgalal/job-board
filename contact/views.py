from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject', 'No Subject')
        email = request.POST.get('email', 'No Email')
        message = request.POST.get('message', '')

        full_message = f"Message from: {email}\n\n{message}"
        recipient = getattr(settings, 'EMAIL_HOST_USER', getattr(settings, 'DEFAULT_FROM_EMAIL', 'admin@example.com'))
        sender = getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com')

        try:
            send_mail(
                subject,
                full_message,
                sender,
                [recipient],
                fail_silently=False,
            )
        except Exception as e:
            logger.error("Failed to send contact email", exc_info=True)
            # Fail securely, don't expose error details to the user
            pass

    return render(request, 'contact/contact.html')
