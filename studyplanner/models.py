from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Module(models.Model):
    id = models.UUIDField(primary_key=True)
    userID = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=128)
    description = models.TextField(max_length=2000)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)


class Study_items(models.Model):
    id = models.UUIDField(max_length=128, primary_key=True)
    moduleID= models.ForeignKey(Module, on_delete=models.CASCADE)
    topic = models.CharField(max_length=128)
    notes = models.TextField(max_length=2000)
    learnedAt = models.DateTimeField(auto_now = True)
    nextReviewAt = models.DateTimeField()
    #lastReviewedAt = models.DateTimeField()
    status = models.CharField()
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)


class Exams(models.Model):
    id = models.UUIDField(max_length=128, primary_key=True)
    moduleID = models.ForeignKey(Module, on_delete=models.CASCADE)
    title = models.CharField(max_length=128)
    dueAt = models.DateTimeField()

class ReviewLogs(models.Model):
    id = models.UUIDField(max_length=128, primary_key=True)
    studyItemId = models.ForeignKey(Study_items, on_delete=models.CASCADE)
    reviewdAt = models.TimeField()
    grade = models.IntegerField()
    wasForgotten = models.BooleanField()
    computedIntervalDays = models.FloatField()
    nextReviewAt = models.DateTimeField()
    note = models.TextField()
    createdAt = models.DateTimeField(auto_now_add=True)

    