from django.db import models

class HealthcareCenter(models.Model):
    CENTER_TYPES = [
        ('JAN_AUSHADHI', 'PM Jan Aushadhi Kendra (Generic Pharmacy)'),
        ('PHC', 'Primary Health Centre (PHC) - प्राथमिक स्वास्थ्य केंद्र'),
        ('CHC', 'Community Health Centre (CHC) - सामुदायिक स्वास्थ्य केंद्र'),
        ('DISTRICT_HOSPITAL', 'Government District Hospital - जिला अस्पताल'),
        ('BLOOD_BANK', 'Government Blood Bank - रक्त केंद्र'),
        ('SUB_CENTRE', 'Health & Wellness Sub-Centre (Ayushman Arogya Mandir)'),
    ]

    name = models.CharField(max_length=200)
    center_type = models.CharField(max_length=30, choices=CENTER_TYPES, default='PHC')
    state = models.CharField(max_length=100, default='Punjab')
    district = models.CharField(max_length=100)
    address = models.TextField()
    pincode = models.CharField(max_length=10)
    contact_number = models.CharField(max_length=20)
    emergency_helpline = models.CharField(max_length=20, default='108')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    timings = models.CharField(max_length=100, default='9:00 AM - 5:00 PM (Emergency 24x7)')
    is_free_care_available = models.BooleanField(default=True, help_text="Zero consultation & medicine charges under Govt Scheme")
    ayushman_bharat_empanelled = models.BooleanField(default=True, help_text="PM-JAY Golden Card accepted")
    services_offered = models.TextField(help_text="OPD, Free Diagnostics, Maternal & Child Care, Immunization, Jan Aushadhi Medicines")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['district', 'name']

    def __str__(self):
        return f"{self.name} - {self.get_center_type_display()} ({self.district})"
