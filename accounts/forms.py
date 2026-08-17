from django import forms
from .models import Profile


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['github_username', 'target_role', 'education', 'experience', 'avatar']
        widgets = {
            'github_username': forms.TextInput(attrs={'class': 'input', 'placeholder': 'GitHub username'}),
            'target_role': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Target role (e.g. Python Developer)'}),
            'education': forms.Textarea(attrs={'class': 'input', 'placeholder': 'Education summary', 'rows': 3}),
            'experience': forms.Textarea(attrs={'class': 'input', 'placeholder': 'Short experience summary', 'rows': 3}),
            'avatar': forms.URLInput(attrs={'class': 'input', 'placeholder': 'Avatar image URL (optional)'}),
        }
