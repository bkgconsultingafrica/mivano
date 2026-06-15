from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')  # Needs MEDIA setup
    icon_class = models.CharField(max_length=50, help_text="Bootstrap icon class, e.g., 'bi-truck'")
    icon_color = models.CharField(max_length=30, help_text="Bootstrap text color class, e.g., 'text-primary'")
    order = models.PositiveIntegerField(default=0, help_text="Order of appearance on the page")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
    


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    quote = models.TextField()
    image = models.ImageField(upload_to='testimonials/', default='testimonials/default.jpg')

    def __str__(self):
        return f"{self.name} - {self.role}"



class Partner(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='partners/')

    def __str__(self):
        return self.name


class Subscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email



class HeroSlide(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='hero/')
    button_text = models.CharField(max_length=50, default="Learn More")
    button_link = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title




class Stakeholder(models.Model):
    number = models.CharField(max_length=5)
    title = models.CharField(max_length=100)
    description = models.TextField()

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f"{self.number} - {self.title}"
        
