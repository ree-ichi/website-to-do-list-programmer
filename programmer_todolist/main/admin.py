from django.contrib import admin
from .models import ProgrammerProfile, Project, ProjectSubmission

@admin.register(ProgrammerProfile)
class ProgrammerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'email', 'phone', 'is_available')  # Hapus experience_years
    list_filter = ('is_available', 'created_at')  # Hapus experience_years
    search_fields = ('full_name', 'email', 'user__username')
    readonly_fields = ('created_at', 'updated_at')
    
    def get_skills_display(self, obj):
        return ', '.join(obj.get_skills_display()) if obj.skills else 'No skills'
    get_skills_display.short_description = 'Skills'

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'assigned_to', 'status', 'priority', 'deadline', 'created_at')
    list_filter = ('status', 'priority', 'created_at')
    search_fields = ('title', 'description', 'assigned_to__full_name')
    date_hierarchy = 'created_at'

@admin.register(ProjectSubmission)
class ProjectSubmissionAdmin(admin.ModelAdmin):
    list_display = ('project', 'submitted_at', 'is_approved')
    list_filter = ('is_approved', 'submitted_at')
    search_fields = ('project__title', 'notes')
