from django.urls import path

from .views import *

urlpatterns = [

    path('', dashboard, name='admin-dashboard'),

    # CATEGORY

    path("categories/", view=ListCategoryView.as_view(), name="admin-list-category"),
    path("categories/create/", view=CreateCategoryView.as_view(), name="admin-create-category"),
    path("categories/update/<int:pk>/", view=UpdateCategoryView.as_view(), name="admin-update-category"),
    path("categories/delete/<int:pk>/", view=DeleteCategoryView.as_view(), name="admin-delete-category"),

    # SUPPLIER

    path("suppliers/", view=ListSupplierView.as_view(), name="admin-list-supplier"),
    path("suppliers/create/", view=CreateSupplierView.as_view(), name="admin-create-supplier"),
    path("suppliers/update/<int:pk>/", view=UpdateSupplierView.as_view(), name="admin-update-supplier"),
    path("suppliers/delete/<int:pk>/", view=DeleteSupplierView.as_view(), name="admin-delete-supplier"),


    # MEDICINE

    path("medicines/", view=ListMedicineView.as_view(), name="admin-list-medicine"),
    path("medicines/create/", view=CreateMedicineView.as_view(), name="admin-create-medicine"),
    path("medicines/update/<int:pk>/", view=UpdateMedicineView.as_view(), name="admin-update-medicine"),
    path("medicines/delete/<int:pk>/", view=DeleteMedicineView.as_view(), name="admin-delete-medicine"),

    # STOCK 
    path("stocks/", view=ListStockView.as_view(), name="admin-list-stock"),
    path("stocks/create/", view=CreateStockView.as_view(), name="admin-create-stock"),
    path("stocks/update/<int:pk>/", view=UpdateStockView.as_view(), name="admin-update-stock"),
    path("stocks/delete/<int:pk>/", view=DeleteStockView.as_view(), name="admin-delete-stock"),


    # ALLOWED PINCODE
    path("allowed-pincodes/", view=ListAllowedPincodeView.as_view(), name="admin-list-allowed-pincode"),
    path("allowed-pincodes/create/", view=CreateAllowedPincodeView.as_view(), name="admin-create-allowed-pincode"),
    path("allowed-pincodes/update/<int:pk>/", view=UpdateAllowedPincodeView.as_view(), name="admin-update-allowed-pincode"),
    path("allowed-pincodes/delete/<int:pk>/", view=DeleteAllowedPincodeView.as_view(), name="admin-delete-allowed-pincode"),

    # ORDERS
    path("orders/", view=ListOrderView.as_view(), name="admin-list-orders"),
    path("orders/report", generate_order_report, name="admin-report-orders"),
    path("orders/<int:pk>/", view=OrderDetailView.as_view(), name="admin-view-order"),
    path("orders/update/<int:pk>/", view=UpdateOrderView.as_view(), name="admin-update-orders"),


    # PAYMENTS

    path("payments/", view=ListPaymentView.as_view(), name="admin-list-payments"),
    path("payments/report", view=generate_payment_report, name="admin-report-payment"),


    # PRESCRIPTION


    path("prescriptions/", view=ListPrescriptionView.as_view(), name="admin-list-prescription"),
    path("prescriptions/<int:prescription_id>/", admin_prescription_detail, name="admin-prescription-detail"),
    path('create-order/<int:prescription_id>/', create_order_from_prescription, name='admin-create-order'),


] 
