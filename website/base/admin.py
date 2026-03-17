from django.contrib import admin
from base.models import Categories,Articles

# Register your models here.
class ArticleAdmin(admin.ModelAdmin):
    list_display=['title','slug','image','category','author','short_description','created_at','status','is_trending']

admin.site.register(Categories)
admin.site.register(Articles,ArticleAdmin)