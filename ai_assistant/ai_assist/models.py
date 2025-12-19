from django.db import models
from django.conf import settings

User=settings.AUTH_USER_MODEL

class HealthProfile(models.Model):
    user=models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="health_profile"
    )
    pregnancy_week =models.PositiveIntegerField(
        null=True,
        blank=True
    )

    symptoms =models.JSONField(
        default=list,
       
        blank=True
    )

    health_conditions=models.JSONField(  
        default=list,
        blank=True
    )
     
    updated_at =models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"HealthProfile({self.user})"
    
