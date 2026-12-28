from django.db import models

class Job(models.Model):

    JOB_TYPE = [
        ('Job', 'Job'),
        ('Internship', 'Internship'),
    ]

    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    job_type = models.CharField(
        max_length=20,
        choices=JOB_TYPE
    )

    salary = models.CharField(max_length=50)

    description = models.TextField()

    last_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title