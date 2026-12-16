from django.contrib.auth.forms import UserCreationForm
from django import forms

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta(UserCreationForm.Meta):
        fields = ("username", "email")
    def save(self,commit=True):
        # اجازه می‌ده قبل از ذخیره شدن کاربر در دیتابیس، اطلاعات بیشتری به شیء User اضافه کنیم----commit=False
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        
        if commit:
            user.save()    
        return user
        
    