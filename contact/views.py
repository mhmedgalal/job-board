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
        formatted_message = f"From: {email}\n\nMessage:\n{message}"

        # Send to the admin/support email, NOT the user's email
        recipient = getattr(settings, 'EMAIL_HOST_USER', getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com'))

        send_mail(
            subject,
            formatted_message,
            recipient,  # Use site email as from
            [recipient],  # Send to site email, preventing open mail relay
            fail_silently=False,
        )
    return render(request, 'contact/contact.html')