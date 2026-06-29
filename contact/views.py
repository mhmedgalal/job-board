from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        message = request.POST.get('message')
        formatted_message = f"Message from: {email}\n\n{message}"
        # Prevent open mail relay by sending contact emails only to our own host user
        # rather than to the arbitrary user-provided email address.
        recipient = getattr(settings, 'EMAIL_HOST_USER', getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com'))
        send_mail(
            subject,
            formatted_message,
            recipient,
            [recipient],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')