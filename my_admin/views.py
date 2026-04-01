from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView 
from django.contrib import messages
from .models import *
from .forms import *

import io
from datetime import datetime
from django.http import FileResponse
from django.shortcuts import render
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors

class AddExtraContextMixin:
    extra_context = {
        
    }

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["extra"] = self.extra_context
        return context
    

# Create your views here.


def dashboard(request):
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status='Pending').count()
    total_medicines = Medicine.objects.count()
    low_stock_count = Stock.objects.filter(status='Low Stock').count()
    total_users = User.objects.count()
    pending_prescriptions = Prescription.objects.filter(reviewed=False).count()

    context = {
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'total_medicines': total_medicines,
        'low_stock_count': low_stock_count,
        'total_users': total_users,
        'pending_prescriptions': pending_prescriptions,

        "extra": {
            "disable_create": True
        }
    }
    
    return render(request, 'my_admin/dashboard.html', context)



# CATEGORY

class ListCategoryView(AddExtraContextMixin, ListView):
    model = Category
    template_name = "my_admin/list-template.html"
    paginate_by = 5 
    ordering = ['id']
    extra_context = {
        "title": "Categories",
        "fields": [field.name for field in Category._meta.get_fields() if not field.is_relation]
    }


class CreateCategoryView(AddExtraContextMixin, CreateView):
    model = Category
    template_name = "my_admin/create-template.html"
    fields = "__all__"
    success_url = reverse_lazy('admin-list-category')

    extra_context = {
        "disable_create": True,
        "form_title": "Add New Category"
    }




class UpdateCategoryView(AddExtraContextMixin, UpdateView):
    model = Category
    template_name = "my_admin/update-template.html"
    fields = "__all__"
    success_url = reverse_lazy('admin-list-category')

    extra_context = {
        "disable_create": True,
        "form_title": "Update Category"
    }

class DeleteCategoryView(AddExtraContextMixin, DeleteView):
    model = Category
    template_name = "my_admin/delete-template.html"
    success_url = reverse_lazy('admin-list-category')

    extra_context = {
        "disable_create": True,
        "form_title": "Delete Category"
    }



# SUPPLIERS

class ListSupplierView(AddExtraContextMixin, ListView):
    model = Supplier
    template_name = "my_admin/list-template.html"
    paginate_by = 5
    ordering = ['id']
    extra_context = {
        "title": "Suppliers",
        "fields": [field.name for field in Supplier._meta.get_fields() if not field.is_relation]
    }

class CreateSupplierView(AddExtraContextMixin, CreateView):
    model = Supplier
    template_name = "my_admin/create-template.html"
    fields = "__all__"
    success_url = reverse_lazy('admin-list-supplier')

    extra_context = {
        "disable_create": True,
        "form_title": "Add New Supplier"
    }

class UpdateSupplierView(AddExtraContextMixin, UpdateView):
    model = Supplier
    template_name = "my_admin/update-template.html"
    fields = "__all__"
    success_url = reverse_lazy('admin-list-supplier')

    extra_context = {
        "disable_create": True,
        "form_title": "Update Supplier"
    }

class DeleteSupplierView(AddExtraContextMixin, DeleteView):
    model = Supplier
    template_name = "my_admin/delete-template.html"
    success_url = reverse_lazy('admin-list-supplier')

    extra_context = {
        "disable_create": True,
        "form_title": "Delete Supplier"
    }


# MEDICINE

class ListMedicineView(AddExtraContextMixin, ListView):
    model = Medicine
    template_name = "my_admin/list-template.html"
    paginate_by = 5
    ordering = ['id']
    extra_context = {
        "title": "Medicines",
        "fields": ["name", "description", "dosage_form","price", "category", "company"]
    }

class CreateMedicineView(AddExtraContextMixin, CreateView):
    model = Medicine
    template_name = "my_admin/create-template.html"
    fields = "__all__"
    success_url = reverse_lazy('admin-list-medicine')

    extra_context = {
        "disable_create": True,
        "form_title": "Add New Medicine"
    }

class UpdateMedicineView(AddExtraContextMixin, UpdateView):
    model = Medicine
    template_name = "my_admin/update-template.html"
    fields = "__all__"
    success_url = reverse_lazy('admin-list-medicine')

    extra_context = {
        "disable_create": True,
        "form_title": "Update Medicine"
    }

class DeleteMedicineView(AddExtraContextMixin, DeleteView):
    model = Medicine
    template_name = "my_admin/delete-template.html"
    success_url = reverse_lazy('admin-list-medicine')

    extra_context = {
        "disable_create": True,
        "form_title": "Delete Medicine"
    }



# STOCK

class ListStockView(AddExtraContextMixin, ListView):
    model = Stock
    template_name = "my_admin/list-template.html"
    paginate_by = 5
    ordering = ['id']
    extra_context = {
        "title": "Stock",
         "fields": [
            "medicine", "batch_number", "manufacture_date", "expiry_date", 
            "status", "quantity"
        ]
    }

class CreateStockView(AddExtraContextMixin, CreateView):
    form_class = StockForm
    template_name = "my_admin/create-template.html"
    success_url = reverse_lazy('admin-list-stock')

    extra_context = {
        "disable_create": True,
        "form_title": "Add New Stock Entry"
    }

class UpdateStockView(AddExtraContextMixin, UpdateView):
    model = Stock
    form_class = StockForm
    template_name = "my_admin/update-template.html"
    success_url = reverse_lazy('admin-list-stock')

    extra_context = {
        "disable_create": True,
        "form_title": "Update Stock"
    }

class DeleteStockView(AddExtraContextMixin, DeleteView):
    model = Stock
    template_name = "my_admin/delete-template.html"
    success_url = reverse_lazy('admin-list-stock')

    extra_context = {
        "disable_create": True,
        "form_title": "Delete Stock Entry"
    }



# ALLOWED PINCODE

class ListAllowedPincodeView(AddExtraContextMixin, ListView):
    model = AllowedPincode
    template_name = "my_admin/list-template.html"
    paginate_by = 10
    ordering = ['id']
    extra_context = {
        "title": "Allowed Pincodes",
        "fields": [field.name for field in AllowedPincode._meta.get_fields() if not field.is_relation]
    }

class CreateAllowedPincodeView(AddExtraContextMixin, CreateView):
    model = AllowedPincode
    template_name = "my_admin/create-template.html"
    fields = "__all__"
    success_url = reverse_lazy('admin-list-allowed-pincode')

    extra_context = {
        "disable_create": True,
        "form_title": "Add Allowed Pincode"
    }

class UpdateAllowedPincodeView(AddExtraContextMixin, UpdateView):
    model = AllowedPincode
    template_name = "my_admin/update-template.html"
    fields = "__all__"
    success_url = reverse_lazy('admin-list-allowed-pincode')

    extra_context = {
        "disable_create": True,
        "form_title": "Update Allowed Pincode"
    }

class DeleteAllowedPincodeView(AddExtraContextMixin, DeleteView):
    model = AllowedPincode
    template_name = "my_admin/delete-template.html"
    success_url = reverse_lazy('admin-list-allowed-pincode')

    extra_context = {
        "disable_create": True,
        "form_title": "Delete Allowed Pincode"
    }



# ORDERS

class ListOrderView(AddExtraContextMixin, ListView):
    model = Order
    template_name = "my_admin/list-template.html"
    paginate_by = 10
    ordering = ['-created_at']
    
    extra_context = {
        "title": "Orders",
        "disable_create": True,
        "disable_delete": True,
        "allow_view_detail": True,
        "allow_print": True,
        "fields": [
            "id", "user", "status", "created_at"
        ]
    }

class UpdateOrderView(AddExtraContextMixin, UpdateView):
    model = Order
    fields = ['status']
    template_name = "my_admin/update-template.html"
    success_url = reverse_lazy('admin-list-orders')

    extra_context = {
        "disable_create": True,
        "form_title": "Update Order"
    }

    def form_valid(self, form):
        order = form.save(commit=False)
        previous_status = self.get_object().status 
        new_status = order.status  

        if new_status == "Cancelled" and previous_status in ["Pending", "Confirmed"]:
            order_items = OrderItem.objects.filter(order=order)
            for item in order_items:
                stock = Stock.objects.get(medicine=item.medicine)
                stock.quantity += item.quantity  
                stock.save()

            payment = Payment.objects.filter(order=order).first()
            if payment:
                payment.status = "Cancelled"
                payment.save()

            messages.success(self.request, f"Order #{order.id} has been cancelled, stock restored, and payment updated.")

        elif new_status == "Delivered" and previous_status in ["Pending", "Confirmed"]:
            payment = Payment.objects.filter(order=order).first()
            if payment:
                payment.status = "Completed"
                payment.save()

            messages.success(self.request, f"Order #{order.id} has been delivered, and payment marked as completed.")

        order.save()
        return super().form_valid(form)



class OrderDetailView(AddExtraContextMixin, DetailView):
    model = Order
    template_name = "my_admin/order-detail.html"
    
    extra_context = {
        "title": "Order Details",
        "disable_create": True,
    }

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        order = self.object
        order_items = order.items.all()
        total_price = sum(item.medicine.price * item.quantity for item in order_items)

        context.update({
            "order_items": order_items,
            "total_price": total_price
        })
        return context
    
def generate_order_report(request):
    if request.method == "POST":
        form = ReportForm(request.POST)
        if form.is_valid():
            month = int(form.cleaned_data['month'])
            year = int(form.cleaned_data['year'])

            orders = Order.objects.filter(created_at__month=month, created_at__year=year).prefetch_related('items', 'user')

            buffer = io.BytesIO()
            doc = SimpleDocTemplate(buffer, pagesize=A4)
            elements = []

            # Table headers
            data = [["Order ID", "User", "Status", "Total Amount", "Payment Status", "Date"]]

            # Table data
            for order in orders:
                total_amount = sum(item.sub_total for item in order.items.all())
                payment = Payment.objects.filter(order=order).first()
                payment_status = payment.status if payment else "No Payment"

                data.append([
                    str(order.id),
                    order.user.username,
                    order.status,
                    f"{total_amount:.2f}",
                    payment_status,
                    order.created_at.strftime("%Y-%m-%d")
                ])

            # Create table
            table = Table(data, colWidths=[60, 80, 80, 100, 100, 80])
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, 0), 12),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
                ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ]))

            elements.append(table)

            # Build PDF
            doc.build(elements)
            buffer.seek(0)

            return FileResponse(buffer, as_attachment=True, filename=f"order_report_{month}_{year}.pdf")

    else:
        form = ReportForm()

    return render(request, "my_admin/report-form.html", {"form": form, "extra": {"disable_create": True}})


# LIST PAYMENTS

class ListPaymentView(AddExtraContextMixin, ListView):
    model = Payment
    template_name = "my_admin/list-template.html"
    paginate_by = 10
    ordering = ['-created_at']

    extra_context = {
        "title": "Payments",
        "disable_create": True,
        "disable_delete": True,
        "disable_action": True,
        "allow_print": True,
        "fields": [
            "id", "order", "payment_method", "transaction_id", "amount", "status", "created_at"
        ]
    }



class ListPrescriptionView(AddExtraContextMixin, ListView):
    model = Prescription
    template_name = "my_admin/list-template.html"
    paginate_by = 10
    ordering = ['-created_at']

    extra_context = {
        "title": "Prescriptions",
        "disable_create": True,
        "disable_update": True,
        "disable_delete": True,
        "allow_view_detail": True,
        "fields": [
            "id", "user", "reviewed", "created_at"
        ]
    }

def generate_payment_report(request):
    if request.method == "POST":
        form = ReportForm(request.POST)
        if form.is_valid():
            month = int(form.cleaned_data['month'])
            year = int(form.cleaned_data['year'])

            # Fetch filtered records
            payments = Payment.objects.filter(created_at__month=month, created_at__year=year).select_related("order__user__profile")

            buffer = io.BytesIO()
            doc = SimpleDocTemplate(buffer, pagesize=A4)
            elements = []

            # Table headers
            data = [["User", "Amount", "Status", "Date"]]

            # Table data
            for payment in payments:
                data.append([
                    str(payment.order.user.profile.fullname),
                    f"{payment.amount:.2f}",
                    payment.status,
                    payment.created_at.strftime("%d-%m-%Y")
                ])

            # Table styling
            table = Table(data, colWidths=[150, 100, 100, 100])
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, 0), 12),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
                ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ]))

            elements.append(table)

            # Build PDF
            doc.build(elements)
            buffer.seek(0)

            return FileResponse(buffer, as_attachment=True, filename=f"payment_report_{month}_{year}.pdf")

    else:
        form = ReportForm()

    return render(request, "my_admin/report-form.html", {"form": form, "extra": {"disable_create": True}})

def admin_prescription_detail(request, prescription_id):
    prescription = get_object_or_404(Prescription, id=prescription_id)

    if request.method == "POST":
        if not prescription.reviewed:
            prescription.reviewed = True
            prescription.save()
            messages.success(request, "Prescription marked as reviewed.")
        else:
            messages.info(request, "Prescription is already reviewed.")
        
        return redirect("admin-prescription-detail", prescription.id)

    return render(request, "my_admin/prescription-detail.html", {"prescription": prescription, "extra": {
        "disable_create": True,
    }})



def create_order_from_prescription(request, prescription_id):
    prescription = get_object_or_404(Prescription, id=prescription_id)

    if request.method == "POST":
        medicines = request.POST.getlist('medicines')  # Selected medicines
        quantities = request.POST.getlist('quantities')  # Entered quantities

        if not medicines or not quantities:
            messages.error(request, "Please select at least one medicine and enter quantities.")
            return redirect('admin-create-order', prescription_id=prescription.id)

        # Create Order
        order = Order.objects.create(user=prescription.user, status="Pending")

        for med_id, qty in zip(medicines, quantities):
            medicine = get_object_or_404(Medicine, id=med_id)
            qty = int(qty)

            if medicine.stock.first().quantity < qty:
                messages.error(request, f"Not enough stock for {medicine.name}.")
                return redirect('admin-create-order', prescription_id=prescription.id)

            # Deduct stock and create order item
            stock = medicine.stock.first()
            stock.quantity -= qty
            stock.save()

            OrderItem.objects.create(order=order, medicine=medicine, quantity=qty)

        messages.success(request, f"Order #{order.id} has been created successfully.")
        return redirect('admin-list-orders')

    medicines = Medicine.objects.filter(stock__status='Available')
    return render(request, 'my_admin/create-order.html', {'prescription': prescription, 'medicines': medicines})