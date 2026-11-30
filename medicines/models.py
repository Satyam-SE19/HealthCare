from django.db import models

class GenericMedicine(models.Model):
    CATEGORY_CHOICES = [
        ('ANTIBIOTIC', 'Antibiotics & Anti-infectives'),
        ('CARDIOVASCULAR', 'Blood Pressure & Heart Care'),
        ('DIABETES', 'Diabetes & Blood Sugar Control'),
        ('ANALGESIC', 'Pain, Fever & Anti-inflammatory'),
        ('GASTRO', 'Antacid, Reflux & Digestion'),
        ('RESPIRATORY', 'Cough, Cold & Asthma Care'),
        ('NUTRITION', 'Vitamins, Iron & Supplements'),
        ('DERMA', 'Skin, Ointments & Allergy'),
    ]

    brand_name = models.CharField(max_length=150, help_text="Market brand name (e.g. Augmentin, Dolo 650, Glycomet)")
    generic_name = models.CharField(max_length=200, help_text="Active pharmaceutical ingredient / Generic salt name")
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='ANALGESIC')
    dosage_form = models.CharField(max_length=50, default='Tablet', help_text="Tablet, Capsule, Syrup, Injection, Ointment")
    strength = models.CharField(max_length=50, default='500 mg', help_text="e.g. 500 mg, 625 mg, 20 mg")
    branded_market_price = models.DecimalField(max_digits=8, decimal_places=2, help_text="Standard branded MRP in ₹")
    jan_aushadhi_price = models.DecimalField(max_digits=8, decimal_places=2, help_text="Jan Aushadhi Kendra price in ₹")
    jan_aushadhi_code = models.CharField(max_length=50, blank=True, help_text="Pradhan Mantri Bhartiya Janaushadhi Pariyojana Code")
    indications = models.TextField(help_text="Clinical conditions treated by this medicine")
    usage_instructions = models.TextField(blank=True, help_text="Typical dosing guidelines and food interactions")
    is_essential_who_nlem = models.BooleanField(default=True, help_text="National List of Essential Medicines (NLEM)")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['brand_name']

    @property
    def savings_amount(self):
        return max(0.0, float(self.branded_market_price) - float(self.jan_aushadhi_price))

    @property
    def savings_percentage(self):
        if self.branded_market_price and float(self.branded_market_price) > 0:
            pct = ((float(self.branded_market_price) - float(self.jan_aushadhi_price)) / float(self.branded_market_price)) * 100
            return round(pct, 1)
        return 0.0

    def __str__(self):
        return f"{self.brand_name} -> {self.generic_name} (Save {self.savings_percentage}%)"
