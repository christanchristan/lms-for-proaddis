from .utils import (
    generate_student_credentials,
    generate_lecturer_credentials,
    send_new_account_email,
)


def post_save_account_receiver(sender, instance=None, created=False, *args, **kwargs):
    """
    Send email notification
    """
    if created:
      if instance.is_student or instance.is_lecturer:
            # Optionally, send the password the admin entered in the form
            send_new_account_email(instance, None)  # pass None if you don't want to send password


   