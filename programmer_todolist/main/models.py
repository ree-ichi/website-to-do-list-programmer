from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class ProgrammerProfile(models.Model):
    # Pilihan skill yang tersedia
    SKILL_CHOICES = [
        # Programming Languages
        ('python', 'Python'),
        ('javascript', 'JavaScript'),
        ('php', 'PHP'),
        ('java', 'Java'),
        ('cpp', 'C++'),
        ('csharp', 'C#'),
        ('go', 'Go'),
        ('rust', 'Rust'),
        ('swift', 'Swift'),
        ('kotlin', 'Kotlin'),
        ('ruby', 'Ruby'),
        ('typescript', 'TypeScript'),
        ('dart', 'Dart'),
        ('scala', 'Scala'),
        # Web Technologies
        ('html', 'HTML'),
        ('css', 'CSS'),
        ('react', 'React'),
        ('vue', 'Vue.js'),
        ('angular', 'Angular'),
        ('nodejs', 'Node.js'),
        ('laravel', 'Laravel'),
        ('django', 'Django'),
        ('flask', 'Flask'),
        ('express', 'Express.js'),
        ('nextjs', 'Next.js'),
        ('nuxtjs', 'Nuxt.js'),
        ('svelte', 'Svelte'),
        # Mobile Development
        ('react_native', 'React Native'),
        ('flutter', 'Flutter'),
        ('ionic', 'Ionic'),
        ('xamarin', 'Xamarin'),
        ('android', 'Android Native'),
        ('ios', 'iOS Native'),
        # Databases
        ('mysql', 'MySQL'),
        ('postgresql', 'PostgreSQL'),
        ('mongodb', 'MongoDB'),
        ('sqlite', 'SQLite'),
        ('redis', 'Redis'),
        ('firebase', 'Firebase'),
        ('oracle', 'Oracle'),
        ('mssql', 'Microsoft SQL Server'),
        # DevOps & Cloud
        ('docker', 'Docker'),
        ('kubernetes', 'Kubernetes'),
        ('aws', 'Amazon Web Services'),
        ('gcp', 'Google Cloud Platform'),
        ('azure', 'Microsoft Azure'),
        ('git', 'Git'),
        ('github', 'GitHub'),
        ('gitlab', 'GitLab'),
        ('jenkins', 'Jenkins'),
        ('terraform', 'Terraform'),
        # Design & UI/UX
        ('uiux', 'UI/UX Design'),
        ('figma', 'Figma'),
        ('adobe_xd', 'Adobe XD'),
        ('photoshop', 'Adobe Photoshop'),
        ('illustrator', 'Adobe Illustrator'),
        ('sketch', 'Sketch'),
        # Data Science & AI
        ('machine_learning', 'Machine Learning'),
        ('deep_learning', 'Deep Learning'),
        ('data_science', 'Data Science'),
        ('tensorflow', 'TensorFlow'),
        ('pytorch', 'PyTorch'),
        ('pandas', 'Pandas'),
        ('numpy', 'NumPy'),
        ('scikit_learn', 'Scikit-learn'),
        # Game Development
        ('unity', 'Unity'),
        ('unreal', 'Unreal Engine'),
        ('godot', 'Godot'),
        ('game_dev', 'Game Development'),
        # Other Technologies
        ('blockchain', 'Blockchain'),
        ('solidity', 'Solidity'),
        ('webgl', 'WebGL'),
        ('graphql', 'GraphQL'),
        ('rest_api', 'REST API'),
        ('microservices', 'Microservices'),
        ('elasticsearch', 'Elasticsearch'),
        ('rabbitmq', 'RabbitMQ'),
        ('apache', 'Apache'),
        ('nginx', 'Nginx'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    skills = models.JSONField(default=list, help_text="Selected programming skills")
    # experience_years = models.IntegerField(default=0)  # DIHAPUS
    is_available = models.BooleanField(default=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name} - {self.user.username}"

    def get_skills_display(self):
        """Return readable skill names"""
        skill_dict = dict(self.SKILL_CHOICES)
        return [skill_dict.get(skill, skill) for skill in self.skills]

    def get_skills_badges(self):
        """Return skills with categories for display"""
        skill_dict = dict(self.SKILL_CHOICES)
        return [{'code': skill, 'name': skill_dict.get(skill, skill)} for skill in self.skills]

# Model lainnya tetap sama...
class Project(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('assigned', 'Assigned'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('approved', 'Approved'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    requirements = models.TextField(blank=True)
    assigned_to = models.ForeignKey('ProgrammerProfile', on_delete=models.SET_NULL, null=True, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_projects')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    deadline = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    approved_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('project_detail', kwargs={'project_id': self.pk})

    def save(self, *args, **kwargs):
        if self.assigned_to and self.status == 'assigned':
            self.assigned_to.is_available = False
            self.assigned_to.save()
        super().save(*args, **kwargs)

class ProjectSubmission(models.Model):
    project = models.OneToOneField(Project, on_delete=models.CASCADE)
    submitted_file = models.FileField(upload_to='submissions/')
    notes = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)
    approval_notes = models.TextField(blank=True)

    def __str__(self):
        return f"Submission for {self.project.title}"
