from django.shortcuts import render
from .models import Project, Testimonial, Partner, HeroSlide, Stakeholder


def index(request):
    slides = HeroSlide.objects.all()
    testimonials = Testimonial.objects.all()
    partners = Partner.objects.all()
    return render(request, 'index.html', {
        
        'testimonials': testimonials,
        'partners': partners,
        'slides': slides
    })



def about(request):
    stakeholders = Stakeholder.objects.all()
    return render(request, 'about.html', {
        'stakeholders': stakeholders        
    })

def coming_soon(request):
    return render(request, 'testimonials.html')


def our_projects(request):
    projects = Project.objects.all()  # ✅ Fetch all projects
    return render(request, 'blog.html', {'projects': projects})


def contact(request):
    return render(request, 'contact.html')



from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.core.mail import EmailMessage
from django.conf import settings

@csrf_exempt  # Optional if you're using AJAX and no CSRF token
def contact_form_submission(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        organization = request.POST.get('organization')
        phone = request.POST.get('phone')
        location = request.POST.get('location')
        reason = request.POST.get('reason')
        title = request.POST.get('title')
        interest = request.POST.get('interest')
        message = request.POST.get('message')
        attachment = request.FILES.get('attachment')

        # Send email to admin
        admin_email = settings.ADMIN_EMAIL  # Set in settings.py
        subject_admin = "New Contact Form Submission"
        body_admin = f"""
        Name: {name}
        Email: {email}
        Organization: {organization}
        Phone: {phone}
        Location: {location}
        Reason: {reason}
        Title: {title}
        Interest: {interest}
        Message: {message}
        """
        email_admin = EmailMessage(subject_admin, body_admin, to=[admin_email])
        if attachment:
            email_admin.attach(attachment.name, attachment.read(), attachment.content_type)
        email_admin.send()

        # Styled confirmation email to user
        subject_user = "Thanks for contacting us!"
        html_body_user = f"""
        <!DOCTYPE html>
        <html>
        <head>
          <style>
            body {{
              font-family: Arial, sans-serif;
              background-color: #f4f4f4;
              padding: 20px;
              color: #333;
            }}
            .email-container {{
            #   background-color: #ffffff;
              padding: 30px;
              max-width: 600px;
              margin: auto;
              border-radius: 8px;
              box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1);
            }}
            h2 {{
              color: white;
              margin-top: 0;
            }}
            p {{
              line-height: 1.6;
            }}
            .footer {{
              margin-top: 20px;
              font-size: 0.9rem;
              color: #777;
            }}
          </style>
        </head>
        <body>
          <div class="email-container">
            <h2>Hello {name},</h2>
            <p>Thank you for reaching out to us. We have received your message and will respond shortly.</p>
            <p>If you have any urgent matters or further questions, feel free to reply to this email.</p>
            <div class="footer">
              Best regards,<br>
              Your Team<br>
              <a href="https://yourwebsite.com" style="color: #007BFF;">www.mivano.org</a>
            </div>
          </div>
        </body>
        </html>
        """

        email_user = EmailMessage(subject_user, html_body_user, to=[email])
        email_user.content_subtype = "html"  # Important: set content type to HTML
        email_user.send()

        return JsonResponse({'success': True})

    return JsonResponse({'success': False, 'error': 'Invalid request'})





from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Subscriber
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

@csrf_exempt
def subscribe_newsletter(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            validate_email(email)
            subscriber, created = Subscriber.objects.get_or_create(email=email)
            if created:
                return JsonResponse({'status': 'success', 'message': 'Subscribed successfully'})
            else:
                return JsonResponse({'status': 'info', 'message': 'You are already subscribed'})
        except ValidationError:
            return JsonResponse({'status': 'error', 'message': 'Invalid email address'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})
