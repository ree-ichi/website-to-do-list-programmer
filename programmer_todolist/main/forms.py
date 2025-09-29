from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import ProgrammerProfile, Project, ProjectSubmission

class SignUpForm(UserCreationForm):
    full_name = forms.CharField(max_length=200, required=True)
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=20, required=False)
    skills = forms.MultipleChoiceField(
        choices=ProgrammerProfile.SKILL_CHOICES,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'original-skills'}),
        required=True,
        help_text="Select your programming skills"
    )
    # experience_years = forms.IntegerField(min_value=0, required=True)  # DIHAPUS

    class Meta:
        model = User
        fields = ('username', 'full_name', 'email', 'phone', 'skills', 'password1', 'password2')  # Hapus experience_years

    def clean_skills(self):
        skills = self.cleaned_data.get('skills')
        if not skills:
            raise forms.ValidationError("Please select at least one skill.")
        return skills

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            ProgrammerProfile.objects.create(
                user=user,
                full_name=self.cleaned_data['full_name'],
                email=self.cleaned_data['email'],
                phone=self.cleaned_data['phone'],
                skills=self.cleaned_data['skills'],
                # experience_years=self.cleaned_data['experience_years']  # DIHAPUS
            )
        return user

class ProfileUpdateForm(forms.ModelForm):
    skills = forms.MultipleChoiceField(
        choices=ProgrammerProfile.SKILL_CHOICES,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'original-skills'}),
        required=True,
        help_text="Select your programming skills"
    )

    class Meta:
        model = ProgrammerProfile
        fields = ['full_name', 'email', 'phone', 'skills', 'is_available', 'profile_picture']  # Hapus experience_years

    def clean_skills(self):
        skills = self.cleaned_data.get('skills')
        if not skills:
            raise forms.ValidationError("Please select at least one skill.")
        return skills

# Forms lainnya tetap sama
class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'assigned_to', 'priority', 'deadline']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['assigned_to'].queryset = ProgrammerProfile.objects.filter(
            is_available=True
        ).exclude(
            project__status__in=['assigned', 'in_progress', 'completed']
        ).distinct()
        self.fields['assigned_to'].empty_label = "-- Pilih programmer (opsional) --"

class ProjectSubmissionForm(forms.ModelForm):
    class Meta:
        model = ProjectSubmission
        fields = ['submitted_file', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 4}),
        }
