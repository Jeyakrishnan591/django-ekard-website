from django.db.models.signals import pre_save,post_save,pre_delete,post_delete
from django.dispatch import receiver
from django.dispatch import send_mail
from .models import User_data,login_data

@receiver(pre_save,sender=login_data)
def berfoer_save(sender,instance,**kwargs):
    print(f'login_data Waiting for create:{instance.login_dataname}')

@receiver(post_save,sender=login_data)
def after_save(sender,instance,created,**kwargs):
    if created:
# Create a log entry
        login_data.objects.create(username=instance.username, email=instance.email, status='created')
        print(f"User created: {instance.username}")

# Send welcome email
        send_mail(
            'Welcome to Our Site',
            f'Hello {instance.username},\n\nThank you for registering!',
            'noreply@gmail.com',
            [instance.email],
            fail_silently=False
        )
    else:
        # Log user update
        login_data.objects.create(username=instance.username, email=instance.email, status='updated')
        print(f"User updated: {instance.username}")
    # if created:
    #     User_data.objects.create(login_dataname=instance.login_dataname,action='created')
    #     print(f'login_data saved sucessfully:{instance.login_dataname}')
    # else:
    #     User_data.objects.create(login_dataname=instance.login_dataname,action='updated')
    #     print(f'login_data Updated saved sucessfully:{instance.login_dataname}')
        
@receiver(pre_delete,sender=login_data)
def berfoer_delete(sender,instance,**kwargs):
    print(f'login_data Waiting for delete:{instance.login_dataname}')
    
@receiver(post_delete,sender=login_data)
def after_delate(sender,instance,**kwargs):
    User_data.objects.create(login_dataname=instance.login_dataname,action='delete')
    print(f'login_data delete:{instance.login_dataname}')
