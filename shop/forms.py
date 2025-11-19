# файл: shop/forms.py

from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "phone", "subject", "message"]
        labels = {
            "name": "Ваше имя",
            "email": "E-mail",
            "phone": "Телефон",
            "subject": "Тема сообщения",
            "message": "Текст сообщения",
        }
        help_texts = {
            "email": "Мы используем ваш e-mail только для ответа.",
            "phone": "Можно не заполнять, если удобнее общаться по e-mail.",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        placeholders = {
            "name": "Например: Анна",
            "email": "Например: example@mail.ru",
            "phone": "+7 (999) 123-45-67",
            "subject": "Кратко опишите вопрос",
            "message": "Расскажите, чем мы можем помочь",
        }

        for name, field in self.fields.items():
            field.widget.attrs.setdefault("class", "form-control")
            if name in placeholders:
                field.widget.attrs.setdefault("placeholder", placeholders[name])

        self.fields["message"].widget.attrs.setdefault("rows", 4)


class ProductSearchForm(forms.Form):
    q = forms.CharField(
        label="Поиск по товарам",
        max_length=100,
        required=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        field = self.fields["q"]
        field.widget.attrs.setdefault("class", "form-control")
        field.widget.attrs.setdefault("placeholder", "Введите название товара или категорию")