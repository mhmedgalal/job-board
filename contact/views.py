from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Security enhancement: Prevent Open Mail Relay
        # Send to admin email instead of user-provided email
        full_message = f"Message from {email}:\n\n{message}"
        # If EMAIL_HOST_USER is not set, use DEFAULT_FROM_EMAIL
        admin_email = settings.EMAIL_HOST_USER if settings.EMAIL_HOST_USER else settings.DEFAULT_FROM_EMAIL

        send_mail(
            subject,
            full_message,
            admin_email,
            [admin_email],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')