from django.db import models
from cloudinary.models import CloudinaryField 

class Project(models.Model):
    code = models.CharField(max_length=100)
    name = models.CharField(max_length=100)

    artwork = models.TextField(blank=True)
    artwork_color = models.CharField(
        max_length=20,
        default="#00ffcc"
    )

    description = models.TextField(blank=True)
    year = models.IntegerField()
    technologies = models.ManyToManyField("Technology", related_name="projetos")
    repository = models.CharField(max_length=512)

    # details
    introduction = models.TextField(blank=True)
    overview = models.TextField(blank=True)
    architecture = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name}"

class ProjectScreenshot(models.Model):
    project = models.ForeignKey(
        Project, 
        on_delete=models.CASCADE, 
        related_name='screenshots'
    )
    image = CloudinaryField(
        'image',
        folder='pw/screenshots/',
        resource_type='image',
        overwrite=False
    )
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"Screenshot of {self.project.name}"

class Technology(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name}"

class Skill(models.Model):
    class SkillType(models.TextChoices):
        HARD = "hard", "Hard Skill"
        SOFT = "soft", "Soft Skill"
        TOOL = "tool", "Tool"
        LANGUAGE = "language", "Language"

    name = models.CharField(max_length=100)
    type = models.CharField(
        max_length=20,
        choices=SkillType.choices,
        default=SkillType.HARD
    )

    def __str__(self):
        return f"{self.name}"

class Degree(models.Model):
    name = models.CharField(max_length=100)
    units = models.ManyToManyField("CurriculumUnit", related_name="degree")

    def __str__(self):
        return f"{self.name}"

class CurriculumUnit(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField()
    semester = models.IntegerField()

    def __str__(self):
        return f"{self.name}"
