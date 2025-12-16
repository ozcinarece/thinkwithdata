from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from ckeditor_uploader.fields import RichTextUploadingField
from django.utils.text import slugify
import math

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="Başlık")
    featured_image = models.ImageField(upload_to='blog/images/', 
                                       blank=True, 
                                       null=True, 
                                       verbose_name="Görsel",
        help_text="Post için ana görsel yükleyin (opsiyonel)")
    image_alt = models.CharField(max_length=200,blank=True,verbose_name="Görsel Alt Metni",help_text="Görsel açıklaması (SEO için önemli)")
    description = models.TextField(blank=True, verbose_name="Açıklama", help_text="Post açıklaması (SEO için önemli)")
    slug = models.SlugField(max_length=200, unique=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Yazar")
    content = RichTextUploadingField(verbose_name="İçerik")
    created_date = models.DateTimeField(auto_now_add=True, verbose_name="Oluşturulma Tarihi")
    updated_date = models.DateTimeField(auto_now=True, verbose_name="Güncellenme Tarihi")
    categories = models.ManyToManyField(
        'Category', 
        blank=True, 
        verbose_name="Kategoriler",
        help_text="Post'un ait olduğu kategoriler",
        limit_choices_to={'is_active': True}  # Sadece aktif kategoriler arasından seçim yapılmasını sağlar
        
    )
    status = models.CharField(
        max_length=10,
        choices=[('draft', 'Taslak'), ('published', 'Yayınlandı')],
        default='draft',
        verbose_name="Durum"
    )

    level = models.CharField(
        choices=[("baslangic", "Başlangıç"),
                ("ileri", "İleri"),
                 ("profesyonel", "Profesyonel")],
        default='Başlangıç',
        verbose_name="Seviye"
    )

    previous_post = models.ManyToManyField(
        "self",
        symmetrical=False,
        null=True,
        blank=True,
        related_name="next_posts"
    )

    @property
    def reading_time(self):
        kelime_sayisi = len(self.content.split())
        okuma_suresi = kelime_sayisi / 220
        return math.ceil(okuma_suresi)

    class Meta:
        ordering = ['-created_date']
        verbose_name = "Gönderi"
        verbose_name_plural = "Gönderiler"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:post_detail', args=[str(self.slug)])
    
    
    

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kategori Adı",unique=True)
    is_active = models.BooleanField(default=True, verbose_name="Aktif mi?")
    slug = models.SlugField(unique=True, blank=True, null=True)
    category_image = models.ImageField(upload_to='blog/images/', 
                                       blank=True, 
                                       null=True, 
                                       verbose_name="Görsel")

    class Meta:
        verbose_name = "Kategori"
        verbose_name_plural = "Kategoriler"

    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
        


class InfographicPost(models.Model):
    title = models.CharField(max_length=200, blank=True)
    featured_image = models.ImageField(upload_to='infographics/')
    image_alt = models.CharField(max_length=200,blank=True,verbose_name="Görsel Alt Metni",help_text="Görsel açıklaması (SEO için önemli)")
    slug = models.SlugField(max_length=120, unique=True, blank=True, verbose_name="Slug")
    description = models.TextField(blank=True, verbose_name="Açıklama", help_text="Post açıklaması (SEO için önemli)")
    content = RichTextUploadingField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Yazar",default=1)
    status = models.CharField(
        max_length=10,
        choices=[('draft', 'Taslak'), ('published', 'Yayınlandı')],
        default='draft',
        verbose_name="Durum"
    )
    categories = models.ManyToManyField(
        'InfographicCategory', 
        blank=True, 
        verbose_name="Kategoriler",
        help_text="Post'un ait olduğu kategoriler",
        limit_choices_to={'is_active': True}  # Sadece aktif kategoriler arasından seçim yapılmasını sağlar
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
        
    def get_absolute_url(self):
        return reverse('blog:vis_detail', args=[str(self.slug)])
    


class InfographicCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kategori Adı", unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True, verbose_name="Slug")
    is_active = models.BooleanField(default=True, verbose_name="Aktif mi?")
    category_image = models.ImageField(
        upload_to='blog/images/', 
        blank=True, 
        null=True, 
        verbose_name="Görsel"
    )

    class Meta:
        verbose_name = "Infografik Kategori"
        verbose_name_plural = "Infografik Kategoriler"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)



class News(models.Model):
    title = models.CharField(max_length=200, verbose_name="Başlık")
    featured_image = models.ImageField(upload_to='blog/images/', 
                                       blank=True, 
                                       null=True, 
                                       verbose_name="Görsel",
        help_text="Post için ana görsel yükleyin (opsiyonel)")
    image_alt = models.CharField(max_length=200,blank=True,verbose_name="Görsel Alt Metni",help_text="Görsel açıklaması (SEO için önemli)")
    description = models.TextField(blank=True, verbose_name="Açıklama", help_text="Post açıklaması (SEO için önemli)")
    slug = models.SlugField(max_length=200, unique=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Yazar")
    content = RichTextUploadingField(verbose_name="İçerik")
    created_date = models.DateTimeField(auto_now_add=True, verbose_name="Oluşturulma Tarihi")
    updated_date = models.DateTimeField(auto_now=True, verbose_name="Güncellenme Tarihi")
    categories = models.ManyToManyField(
        'NewsCategory', 
        blank=True, 
        verbose_name="Kategoriler",
        help_text="Post'un ait olduğu kategoriler",
        limit_choices_to={'is_active': True}  # Sadece aktif kategoriler arasından seçim yapılmasını sağlar
        
    )
    status = models.CharField(
        max_length=10,
        choices=[('draft', 'Taslak'), ('published', 'Yayınlandı')],
        default='draft',
        verbose_name="Durum"
    )

    @property
    def reading_time(self):
        kelime_sayisi = len(self.content.split())
        okuma_suresi = kelime_sayisi / 220
        return math.ceil(okuma_suresi)

    class Meta:
        ordering = ['-created_date']
        verbose_name = "Haber"
        verbose_name_plural = "Haberler"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:news_detail', args=[str(self.slug)])
    


class NewsCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kategori Adı",unique=True)
    is_active = models.BooleanField(default=True, verbose_name="Aktif mi?")
    slug = models.SlugField(unique=True, blank=True, null=True)
    category_image = models.ImageField(upload_to='blog/images/', 
                                       blank=True, 
                                       null=True, 
                                       verbose_name="Görsel")

    class Meta:
        verbose_name = "Haber Kategori"
        verbose_name_plural = "Haber Kategoriler"

    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)