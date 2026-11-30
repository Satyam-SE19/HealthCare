from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .models import GenericMedicine

def medicine_catalog(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()

    medicines = GenericMedicine.objects.all()

    if query:
        medicines = medicines.filter(
            Q(brand_name__icontains=query) |
            Q(generic_name__icontains=query) |
            Q(indications__icontains=query)
        )

    if category:
        medicines = medicines.filter(category=category)

    categories = GenericMedicine.CATEGORY_CHOICES

    return render(request, 'medicines/catalog.html', {
        'medicines': medicines,
        'query': query,
        'category': category,
        'categories': categories,
    })


def savings_calculator(request):
    all_medicines = GenericMedicine.objects.all().order_by('brand_name')
    selected_ids = request.GET.getlist('med_id')

    selected_meds = []
    total_branded = 0.0
    total_generic = 0.0
    monthly_savings = 0.0
    yearly_savings = 0.0

    if selected_ids:
        selected_meds = GenericMedicine.objects.filter(id__in=selected_ids)
        for med in selected_meds:
            total_branded += float(med.branded_market_price)
            total_generic += float(med.jan_aushadhi_price)

        monthly_savings = total_branded - total_generic
        yearly_savings = monthly_savings * 12

    return render(request, 'medicines/savings_calculator.html', {
        'all_medicines': all_medicines,
        'selected_meds': selected_meds,
        'selected_ids': [int(i) for i in selected_ids if i.isdigit()],
        'total_branded': round(total_branded, 2),
        'total_generic': round(total_generic, 2),
        'monthly_savings': round(monthly_savings, 2),
        'yearly_savings': round(yearly_savings, 2),
    })


@login_required
def pharmacist_portal(request):
    if not request.user.is_pharmacist and not request.user.is_staff:
        return redirect('core:dashboard')

    medicines = GenericMedicine.objects.all()
    pharmacy_info = getattr(request.user, 'pharmacist_profile', None)

    return render(request, 'medicines/pharmacist_portal.html', {
        'medicines': medicines,
        'pharmacy_info': pharmacy_info,
    })
