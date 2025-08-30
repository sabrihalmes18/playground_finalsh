from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField
from django.utils.text import slugify

class Page(models.Model):
    title = models.CharField(max_length=150)
    subtitle = models.CharField(max_length=200, blank=True)
    slug = models.SlugField(unique=True, max_length=180, blank=True)
    content = RichTextField()
    image = models.ImageField(upload_to='pages/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pages')

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:170]
            slug = base
            count = 1
            while Page.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                count += 1
                slug = f"{base}-{count}"
            self.slug = slug
        super().save(*args, **kwargs)
