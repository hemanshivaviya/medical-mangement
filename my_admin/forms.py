from django import forms
import datetime
from .models import *

class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = "__all__"
        widgets = {
            'manufacture_date': forms.DateInput(attrs={'type': 'date'}),
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['fullname', 'phone', 'date_of_birth', 'gender']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['street', 'city', 'state', 'pincode', 'country']


class CheckoutForm(forms.ModelForm):
    street = forms.CharField(max_length=255)
    city = forms.CharField(max_length=100)
    state = forms.CharField(max_length=100)
    pincode = forms.CharField(max_length=10)
    country = forms.CharField(max_length=100, initial='India')
    address_type = forms.ChoiceField(choices=Address.ADDRESS_TYPE_CHOICES, initial='SHIPPING')

    class Meta:
        model = Profile
        fields = ['phone', 'date_of_birth', 'gender']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user:
            self.user = user
            profile = Profile.objects.filter(user=user).first()
            address = Address.objects.filter(user=user, is_primary=True).first()

            if profile:
                self.fields['phone'].initial = profile.phone
                self.fields['date_of_birth'].initial = profile.date_of_birth
                self.fields['gender'].initial = profile.gender

            if address:
                self.fields['street'].initial = address.street
                self.fields['city'].initial = address.city
                self.fields['state'].initial = address.state
                self.fields['pincode'].initial = address.pincode
                self.fields['country'].initial = address.country
                self.fields['address_type'].initial = address.address_type

    def save(self, commit=True):
        profile = super().save(commit=False)
        profile.user = self.user 
        profile.save()

        Address.objects.update_or_create(
            user=self.user, is_primary=True,
            defaults={
                'street': self.cleaned_data['street'],
                'city': self.cleaned_data['city'],
                'state': self.cleaned_data['state'],
                'pincode': self.cleaned_data['pincode'],
                'country': self.cleaned_data['country'],
                'address_type': self.cleaned_data['address_type'],
            }
        )

        return profile


class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ["image"]
        widgets = {
            "image": forms.ClearableFileInput(attrs={"class": "form-control"})
        }


class OrderFromPrescriptionForm(forms.Form):
    medicines = forms.ModelMultipleChoiceField(
        queryset=Medicine.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        label="Select Medicines"
    )
    quantities = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 3}),
        help_text="Enter quantities for each medicine in order (comma-separated)."
    )

    def clean_quantities(self):
        data = self.cleaned_data['quantities']
        quantities = [q.strip() for q in data.split(',') if q.strip().isdigit()]
        if not quantities:
            raise forms.ValidationError("Please enter valid quantities.")
        return list(map(int, quantities))
    

class OrderItemForm(forms.ModelForm):
    medicine = forms.ModelChoiceField(queryset=Medicine.objects.filter(stock__status='Available'))
    quantity = forms.IntegerField(min_value=1)

    class Meta:
        model = OrderItem
        fields = ['medicine', 'quantity']


class ReportForm(forms.Form):
    current_year = datetime.datetime.now().year
    month_choices = [(i, datetime.date(2000, i, 1).strftime('%B')) for i in range(1, 13)]
    year_choices = [(y, y) for y in range(current_year, current_year - 5, -1)]

    month = forms.ChoiceField(choices=month_choices, label="Select Month")
    year = forms.ChoiceField(choices=year_choices, label="Select Year", initial=current_year)