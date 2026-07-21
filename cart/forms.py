import re
from django import forms

PHONE_PATTERN = re.compile(r'^\+?[0-9]{7,15}$')

class CheckoutForm(forms.Form):
    phone = forms.CharField(
        label="Telefon raqami",
        max_length=15,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+998901234567',
            'pattern': r'^\+?[0-9]{7,15}$',
            'title': "Faqat raqamlar va '+' belgisi boshida. Maksimal uzunlik: 15 raqam."
        })
    )

    comment = forms.CharField(
        label="Izoh",
        required=False,
        max_length=150,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 2,
            'placeholder': 'Misol: Soat 18 dan keyin uyda odam bo`ladi.'
        })
    )

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()
        if not PHONE_PATTERN.match(phone):
            raise forms.ValidationError(
                "Telefon raqami noto'g'ri. Faqat raqamlar va boshida '+' belgisi bo'lishi mumkin (masalan: +998901234567)."
            )
        return phone
# from django import forms

# class CheckoutForm(forms.Form):
#     phone = forms.CharField(
#         label="Telefon raqami",
#         max_length=15,
#         required=True,
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#             'placeholder': '+998901234567',
#             'pattern': r'^\+?[0-9]{7,15}$',
#             'title': "Faqat raqamlar va '+' belgisi boshida. Maksimal uzunlik: 15 raqam."
#         })
#     )

#     comment = forms.CharField(
#         label="Izoh",
#         required=False,
#         max_length=150,
#         widget=forms.Textarea(attrs={
#             'class': 'form-control',
#             'rows': 2,
#             'placeholder': 'Misol: Soat 18 dan keyin uyda odam bo`ladi.'
#         })
#     )