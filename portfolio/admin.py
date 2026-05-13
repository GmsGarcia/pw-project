from django.contrib import admin
from .models import (
    Project, 
    Technology, 
    Degree, 
    CurriculumUnit, 
    Skill, 
    ProjectScreenshot
)


class ProjectScreenshotInline(admin.TabularInline):
    model = ProjectScreenshot
    extra = 1
    fields = ('image', 'caption', 'order')
    ordering = ('order',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "year")
    search_fields = ("name", "code")
    list_filter = ("year", "technologies")
    filter_horizontal = ("technologies",)
    
    fieldsets = (
        ("Identity", {
            "fields": ("name", "code", "year"),
        }),
        ("Visual (ASCII)", {
            "fields": ("artwork", "artwork_color"),
            "classes": ("collapse",),
        }),
        ("Content", {
            "fields": ("description",),
            "classes": ("collapse",),
        }),
        ("Links", {
            "fields": ("repository",),
            "classes": ("collapse",),
        }),
        ("Details", {
            "fields": ("overview", "introduction", "architecture"),
            "classes": ("collapse",),
        }),
        ("Tech Stack", {
            "fields": ("technologies",),
            "classes": ("collapse",),
        }),
    )
    
    inlines = [ProjectScreenshotInline]


@admin.register(ProjectScreenshot)
class ProjectScreenshotAdmin(admin.ModelAdmin):
    list_display = ('project', 'caption', 'order')
    list_filter = ('project',)
    search_fields = ('caption', 'project__name')
    ordering = ('project', 'order')


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Degree)
class DegreeAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(CurriculumUnit)
class CurriculumUnitAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    search_fields = ("name",)
    list_display = ("name", "type")
    list_filter = ("type",)
