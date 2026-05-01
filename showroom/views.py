from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
from django.urls import reverse_lazy
from django.db.models import Q
from django.http import HttpResponse
from .models import Branch, Seller, Car
from .forms  import CarForm, SellerForm

class BranchListView(ListView):
    model               = Branch
    template_name       = 'showroom/branch_list.html'
    context_object_name = 'branches'

class BranchDetailView(DetailView):
    model               = Branch
    template_name       = 'showroom/branch_detail.html'
    context_object_name = 'branch'

    # 🔑 KEY CONCEPT: add extra context from related models
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        # branch.cars uses the related_name we set on Car.branch
        ctx['cars']    = self.object.cars.select_related('seller')
        # branch.sellers uses the ManyToManyField related_name
        ctx['sellers'] = self.object.sellers.filter(is_active=True)
        return ctx
    
class CarListView(ListView):
    model               = Car
    template_name       = 'showroom/car_list.html'
    context_object_name = 'cars'
    queryset            = Car.objects.select_related('branch', 'seller')

class CarCreateView(CreateView):
    model         = Car
    form_class    = CarForm
    template_name = 'showroom/car_form.html'
    success_url   = reverse_lazy('car-list')

class CarUpdateView(UpdateView):
    model         = Car
    form_class    = CarForm
    template_name = 'showroom/car_form.html'
    success_url   = reverse_lazy('car-list')

class CarDeleteView(DeleteView):
    model         = Car
    template_name = 'showroom/car_confirm_delete.html'
    success_url   = reverse_lazy('car-list')

class CarSearchView(ListView):
    model               = Car
    template_name       = 'showroom/partials/car_table.html'
    context_object_name = 'cars'

    def get_queryset(self):
        q = self.request.GET.get('q', '')
        qs = Car.objects.select_related('branch', 'seller')
        if q:
            qs = qs.filter(
                Q(make__icontains=q)  |
                Q(model__icontains=q) |
                Q(branch__name__icontains=q)
            )
        return qs
    
class SellerListView(ListView):
    model               = Seller
    template_name       = 'showroom/seller_list.html'
    context_object_name = 'sellers'
    queryset            = Seller.objects.prefetch_related('branches')


class SellerDetailView(DetailView):
    model               = Seller
    template_name       = 'showroom/seller_detail.html'
    context_object_name = 'seller'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['cars'] = self.object.cars.select_related('branch')
        return ctx


class SellerCreateView(CreateView):
    model         = Seller
    form_class    = SellerForm
    template_name = 'showroom/seller_form.html'
    success_url   = reverse_lazy('seller-list')


class SellerUpdateView(UpdateView):
    model         = Seller
    form_class    = SellerForm
    template_name = 'showroom/seller_form.html'
    success_url   = reverse_lazy('seller-list')


class SellerDeleteView(DeleteView):
    model         = Seller
    template_name = 'showroom/seller_confirm_delete.html'
    success_url   = reverse_lazy('seller-list')

class CarInlineDeleteView(DeleteView):
    model = Car

    def form_valid(self, form):
        self.object.delete()
        return HttpResponse('')