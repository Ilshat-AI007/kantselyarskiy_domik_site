from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q

from .models import Category, Product
from .forms import ContactForm, ProductSearchForm


def home(request):
    """Главная страница магазина"""
    categories = Category.objects.all().order_by("name")

    context = {
        "categories": categories,
        "page_title": "Канцелярский домик — магазин канцтоваров в Уфе",
    }
    return render(request, "shop/home.html", context)


def category_list(request):
    """Список всех категорий"""
    categories = Category.objects.all().order_by("name")

    context = {
        "categories": categories,
        "page_title": "Категории товаров — Канцелярский домик",
    }
    return render(request, "shop/category_list.html", context)


def category_detail(request, pk):
    """Страница одной категории с товарами"""
    category = get_object_or_404(Category, pk=pk)
    products = category.products.filter(is_available=True).order_by("name")

    context = {
        "category": category,
        "products": products,
        "page_title": f"{category.name} — товары",
    }
    return render(request, "shop/category_detail.html", context)


def contacts(request):
    """Страница с контактной информацией и формой обратной связи"""
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  # сохраняем сообщение в базу
            messages.success(
                request,
                "Спасибо! Ваше сообщение отправлено. "
                "Мы свяжемся с вами в ближайшее время.",
            )
            return redirect("contacts")
    else:
        form = ContactForm()

    context = {
        "page_title": "Контакты — Канцелярский домик",
        "form": form,
    }
    return render(request, "shop/contacts.html", context)

def product_search(request):
    """Поиск по товарам"""
    form = ProductSearchForm(request.GET or None)
    query = ""
    results = []

    if form.is_valid():
        query = form.cleaned_data["q"].strip()
        if query:
            results = (
                Product.objects.filter(
                    Q(name__icontains=query)
                    | Q(description__icontains=query)
                    | Q(category__name__icontains=query),
                    is_available=True,
                )
                .select_related("category")
                .order_by("name")
            )

    context = {
        "page_title": "Поиск по товарам — Канцелярский домик",
        "form": form,
        "query": query,
        "results": results,
    }
    return render(request, "shop/search_results.html", context)

def about(request):
    """Страница 'О магазине'"""
    context = {
        "page_title": "О магазине — Канцелярский домик",
    }
    return render(request, "shop/about.html", context)

def privacy(request):
    """Политика конфиденциальности / обработка персональных данных"""
    context = {
        "page_title": "Политика конфиденциальности — Канцелярский домик",
    }
    return render(request, "shop/privacy.html", context)