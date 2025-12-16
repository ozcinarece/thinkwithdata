from django.contrib import admin
from .models import Post, Category, InfographicPost, InfographicCategory,News,NewsCategory



@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created_date', 'status']
    list_filter = ['status', 'created_date', 'author']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    raw_id_fields = ['author']
    date_hierarchy = 'created_date'
    ordering = ['status', '-created_date']


@admin.register(News)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created_date', 'status']
    list_filter = ['status', 'created_date', 'author']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    raw_id_fields = ['author']
    date_hierarchy = 'created_date'
    ordering = ['status', '-created_date']


@admin.register(Category)
class PostAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active']
    list_filter = ['name', 'is_active']
    search_fields = ['name', 'is_active']


@admin.register(NewsCategory)
class PostAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active']
    list_filter = ['name', 'is_active']
    search_fields = ['name', 'is_active']



def image_preview(self, obj):
        """Liste görünümünde küçük görsel önizlemesi"""
        if obj.featured_image:
            return format_html(
                '<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 4px;" />',
                obj.featured_image.url
            )
        return "Görsel yok"

image_preview.short_description = "Önizleme"

def image_preview_large(self, obj):
    """Detay görünümünde büyük görsel önizlemesi"""
    if obj.featured_image:
        return format_html(
            '<img src="{}" style="max-width: 300px; max-height: 200px; object-fit: contain;" />',
            obj.featured_image.url
        )
    return "Görsel yüklenmemiş"
image_preview_large.short_description = "Görsel Önizlemesi"

def has_image(self, obj):
    """Görselin olup olmadığını göster"""
    if obj.featured_image:
        return format_html('<span style="color: green;">✓ Var</span>')
    return format_html('<span style="color: red;">✗ Yok</span>')
has_image.short_description = "Görsel"

# Form widget'larını özelleştir
def get_form(self, request, obj=None, **kwargs):
    form = super().get_form(request, obj, **kwargs)
    
    # Image alt text alanını daha kullanışlı hale getir
    if 'image_alt' in form.base_fields:
        form.base_fields['image_alt'].widget.attrs.update({
            'placeholder': 'Görsel açıklaması yazın...',
            'class': 'vTextField'
        })



@admin.register(InfographicPost)
class InfographicPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'status')
    list_filter = ('status', 'created_at')
    search_fields = ('title', 'content')


@admin.register(InfographicCategory)
class PostAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active']
    list_filter = ['name', 'is_active']
    search_fields = ['name', 'is_active']