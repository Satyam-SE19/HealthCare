from django.contrib import admin
from .models import GenericMedicine

@admin.register(GenericMedicine)
class GenericMedicineAdmin(admin.ModelAdmin):
    list_display = ('brand_name', 'generic_name', 'category', 'strength', 'branded_market_price', 'jan_aushadhi_price', 'savings_percentage')
    list_filter = ('category', 'is_essential_who_nlem')
    search_fields = ('brand_name', 'generic_name', 'jan_aushadhi_code')
