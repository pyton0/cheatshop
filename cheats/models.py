from django.db import models
from django.contrib.auth.models import User
from django.db.models import DateTimeField


class Cheat(models.Model):
    GAME_CHOICES = [
        ('rust', 'Rust'),
        ('csgo', 'CS:GO'),
    ]
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    game = models.CharField(max_length=10, choices=GAME_CHOICES)
    download_link = models.URLField()

    def _str_(self):
        return f"{self.name} ({self.get_game_display()})"



class Order(models.Model):
    STATUS_CHOICES = [
        ('pending','Не оплачено'),
        ('paid','Оплачено'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cheat = models.ForeignKey('Cheat', on_delete=models.CASCADE)
    status = models.CharField(max_length=10,choices=STATUS_CHOICES,default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} - {self.cheat.name} - {self.get_status_display()}'