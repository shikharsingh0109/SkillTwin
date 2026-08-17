from django.db import models
from django.conf import settings


class Profile(models.Model):
	user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	github_username = models.CharField(max_length=150, blank=True, null=True)
	target_role = models.CharField(max_length=200, blank=True, null=True)
	education = models.TextField(blank=True, null=True)
	experience = models.TextField(blank=True, null=True)
	# Use URLField for avatar to avoid requiring Pillow in this dev environment
	avatar = models.URLField(blank=True, null=True)

	def __str__(self):
		return f"Profile({self.user.username})"
