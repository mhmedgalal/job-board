from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def contact(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # SECURITY FIX: Prevent Open Mail Relay by sending to the site admin, not the user-provided email
        recipient = settings.EMAIL_HOST_USER if getattr(settings, 'EMAIL_HOST_USER', None) else settings.DEFAULT_FROM_EMAIL
        full_message = f"Contact request from {email}:\n\n{message}"

        send_mail(
            subject,
            full_message,
            settings.EMAIL_HOST_USER,
            [recipient],
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')