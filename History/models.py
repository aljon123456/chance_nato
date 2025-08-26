from django.db import models
from django.contrib.auth.models import User
from Tweets.models import Tweet

class History(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='history_actions')
    method = models.CharField(max_length=50)
    tweet = models.ForeignKey(Tweet, on_delete=models.CASCADE, related_name='history_logs')
    date = models.DateTimeField(auto_now_add=True)
    summary = models.TextField()

    def __str__(self):
        return f'{self.method} by {self.user.username}'