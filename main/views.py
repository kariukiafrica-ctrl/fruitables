from django.shortcuts import render, redirect
from django.urls import reverse
from .models import Product


CATEGORIES = [
    {'slug': 'all', 'name': 'All'},
] + [{'slug': c[0], 'name': c[1]} for c in Product.CATEGORY_CHOICES]


def get_cart(request):
    return request.session.get('cart', [])


def _filter_products(category='all', q=''):
    products = Product.objects.filter(is_active=True)
    if category and category != 'all':
        products = products.filter(category=category)
    if q:
        products = products.filter(name__icontains=q) | products.filter(description__icontains=q)
    return products


def page(request, page_name='index'):
    page_name = page_name.rstrip('/')
    if page_name.endswith('.html'):
        template_name = page_name
    else:
        template_name = f"{page_name}.html"

    if page_name not in ['index', 'shop', 'shop-detail', 'cart', 'contact', 'testimonial', '404', 'chackout']:
        return render(request, '404.html', status=404)

    category = request.GET.get('category', 'all')
    q = request.GET.get('q', '')
    context = {
        'cart_count': len(get_cart(request)),
        'categories': CATEGORIES,
        'active_category': category,
        'search_query': q,
    }

    if page_name in ['index', 'shop']:
        context['products'] = _filter_products(category=category, q=q)

    if page_name == 'shop-detail':
        slug = request.GET.get('slug', 'apple')
        try:
            product = Product.objects.get(slug=slug, is_active=True)
        except Product.DoesNotExist:
            return render(request, '404.html', status=404)
        context['product'] = product

    if page_name == 'cart':
        context['cart_items'] = get_cart(request)

    return render(request, template_name, context)


def search(request):
    q = request.GET.get('q', '').strip()
    category = request.GET.get('category', 'all')
    return redirect(f"{reverse('page', kwargs={'page_name': 'shop'})}?q={q}&category={category}")


def add_to_cart(request):
    item = request.GET.get('item', 'Unknown item')
    cart = get_cart(request)
    cart.append(item)
    request.session['cart'] = cart
    next_page = request.GET.get('next', reverse('page', kwargs={'page_name': 'shop'}))
    return redirect(next_page)


def cart_view(request):
    context = {
        'cart_count': len(get_cart(request)),
        'cart_items': get_cart(request),
    }
    return render(request, 'cart.html', context)
