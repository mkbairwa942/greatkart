# import imp
from django.conf import settings
from django.core.mail import send_mail




# def send_account_activation_email(email , email_token):
#     # return
#     print(f"📧 Sending activation email to {email} with token {email_token}")  # Debug
#     subject = 'Your account needs to be verified'
#     email_from = settings.EMAIL_HOST_USER
#     message = f'Hi, click on the link to activate your account http://127.0.0.1:8000/accounts/activate/{email_token}'
#     send_mail(subject , message , email_from , [email])
#     print("✅ Email send function executed") 

def send_account_activation_email(email, email_token):
    # Create the activation link
    activation_link = f"http://127.0.0.1:8000/accounts/activate/{email_token}/"  
    # For production, replace with your domain: https://yourdomain.com/accounts/activate/{email_token}/

    subject = "Activate your account"
    message = f"Hi,\n\nClick the link below to verify your account:\n{activation_link}\n\nIf you did not register, please ignore this email."

    send_mail(
        subject,
        message,
        settings.EMAIL_HOST_USER,  # From email
        [email],                   # To email
        fail_silently=False,
    )