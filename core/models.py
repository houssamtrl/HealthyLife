from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    GOALS = [('Bulking', 'Bulking'), ('Cutting', 'Cutting'), ('Stay Fit', 'Stay Fit')]
    DISEASES = [('None', 'None'), ('Cardiac', 'Cardiac'), ('Metabolic', 'Metabolic')]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    height = models.FloatField()
    weight = models.FloatField()
    age = models.IntegerField()
    disease = models.CharField(max_length=50, choices=DISEASES, default='None')
    goal = models.CharField(max_length=50, choices=GOALS, default='Stay Fit')

    def __str__(self):
        return f"{self.user.username}'s profile"
class DailyPlan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    training = models.TextField()
    nutrition = models.TextField()

    def __str__(self):
        return f"{self.user.username} - {self.date}"
