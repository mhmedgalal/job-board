from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # 🛡️ Sentinel: Fix Open Mail Relay
        # Do not send emails to the arbitrary user input email.
        # Send it to the application owner instead.
        formatted_message = f"Message from: {email}\n\n{message}"
        send_mail(
            subject,
            formatted_message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.EMAIL_HOST_USER or settings.DEFAULT_FROM_EMAIL],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')