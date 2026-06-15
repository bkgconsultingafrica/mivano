from django.contrib import admin
from .models import Project, Testimonial, Partner, Subscriber, HeroSlide, Stakeholder
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)


admin.site.register(Testimonial)
admin.site.register(Partner)
admin.site.register(Subscriber)
admin.site.register(HeroSlide)



@admin.register(Stakeholder)
class StakeholderAdmin(admin.ModelAdmin):
    list_display = ('number', 'title')




