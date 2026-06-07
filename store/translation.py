from . models import Category, Subcategory, Product
from modeltranslation.translator import TranslationOptions, register

@register (Category)
class CategoryTranslationOptions (TranslationOptions):
    fields = ('category_name', )

@register (Subcategory)
class SubCategoryTranslationOptions (TranslationOptions):
    fields = ('sub_category_name', )

@register (Product)
class ProductTranslationOptions (TranslationOptions):
    fields = ('product_name', 'description')
