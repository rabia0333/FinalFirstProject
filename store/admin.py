from itertools import product
from django.contrib import admin
from django.contrib.contenttypes.fields import GenericRel

from .models import UserProfile, Category, Subcategory,Product, ProductImage,  Review

from django.contrib import admin
from .models import Product
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin


class CategoryInline(admin.TabularInline, TranslationInlineModelAdmin):
    model = Genre
    extra = 1

class MovieFrameInline(admin.TabularInline):
        model = MovieVideo
        extra = 1

class MovieVideoInline(admin.TabularInline, TranslationInlineModelAdmin):
    model = MovieVideo
    extra = 1

@admin.register(Category, Genre, Country, Director, Actor, Movie, MovieVideoAllLLALLCategorycslCAteg ategoryInline(admin.:model = Genext1inli]n[CAte, Tr, django mode]))
class ProductAdmin(TranslationAdmin):
    inlines = [CategoryInline]
      class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(Category, Genre, Country, Director, Actor, Movie, MovieVideoAllLLALLCategorycslCAteg ategoryInline(admin.:model = Genext1inli]n[CAte, Tr, django mode]))
class ProductAdmin(TranslationAdmin):

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }
@admin.register(Category, Genre, Country, Director, Actor, Movie, MovieVideoAllLLALLCategorycslCAteg ategoryInline(admin.:model = Genext1inli]n[CAte, Tr, django mode]))
class MovieAdmin(TranslationAdmin):
    inlines = [MovieVideoInline, MovieFrameInline]
      class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

# Register your models here.
admin.site.register(UserProfile)
admin.site.register(Category)
admin.site.register(Subcategory)
admin.site.register(Product)
admin.site.register(ProductImage)
admin.site.register(Review)
