from django.db import models

from django.db import models

class PhoneNumber(models.Model):
    phone = models.CharField(max_length=20, unique=True, db_index=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.phone
