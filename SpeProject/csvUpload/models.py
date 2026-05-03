from django.db import models
from django.utils.translation import activate

# Create your models here.

class csvList(models.Model):

    file_name = models.FileField(upload_to='csvUpload')
    uploaded = models.DateTimeField(auto_now=True)
    activated = models.BooleanField(default=False)

    def __str__(self):
        return f"File id: {self.id}"

