from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
import uuid
# Create your models here.


class Module(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable= False )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=128)
    description = models.TextField(max_length=2000, blank=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class StudyItem(models.Model):
    id = models.UUIDField(primary_key=True)
    module= models.ForeignKey(Module, on_delete=models.CASCADE)
    topic = models.CharField(max_length=128)
    notes = models.TextField(max_length=2000, blank= True)
    learnedAt = models.DateTimeField(auto_now_add= True)
    nextReviewAt = models.DateTimeField()
    #lastReviewedAt = models.DateTimeField()
    status = models.CharField(max_length=20, choices=(
        ('new', 'new'),
        ('learning','Learning'),
        ('reviewing', 'Reviewing'),
        ('mastered', 'Mastered'),
        ('archived','Archived'),
    ))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.topic


class Exams(models.Model):
    id = models.UUIDField(primary_key=True)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    title = models.CharField(max_length=128)
    dueAt = models.DateTimeField()

    def __str__(self):
        return self.title

class ReviewLog(models.Model):
    id = models.UUIDField(primary_key=True)
    study_item = models.ForeignKey(StudyItem, on_delete=models.CASCADE, related_name="review_logs")
    reviewedAt = models.DateTimeField(auto_now_add=True)
    grade = models.IntegerField(validators= [MinValueValidator(0), MaxValueValidator(5)])
    wasForgotten = models.BooleanField(default=False)
    computedIntervalDays = models.FloatField()
    nextReviewAt = models.DateTimeField()
    note = models.TextField(blank= True)
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.study_item.topic



    