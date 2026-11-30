from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts.views import emergency_card_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('accounts/', include('accounts.urls')),
    path('appointments/', include('appointments.urls')),
    path('records/', include('records.urls')),
    path('telemedicine/', include('telemedicine.urls')),
    path('ai/', include('ai_engine.urls')),
    path('medicines/', include('medicines.urls')),
    path('locator/', include('locator.urls')),
    path('analytics/', include('analytics.urls')),
    
    # Direct Lifesaver QR scan route: /emergency/<uuid>/
    path('emergency/<uuid:patient_uuid>/', emergency_card_view, name='emergency_scan'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
