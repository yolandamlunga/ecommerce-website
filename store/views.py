from django.shortcuts import redirect, render
from django.http import JsonResponse

# Product database
PRODUCTS = {
    1: {'id': 1, 'name': 'Lip Filler', 'price': 8.00, 'image': 'images/lipfiller.png', 'desc': 'Premium lip filler for plump, fuller lips'},
    2: {'id': 2, 'name': 'BBL Cream', 'price': 18.00, 'image': 'images/bbl.png', 'desc': 'Brazilian Butt Lift cream for enhanced curves'},
    3: {'id': 3, 'name': 'Face Serum', 'price': 12.50, 'image': 'images/face serum.jpg', 'desc': 'Anti-aging face serum with vitamin C'},
    4: {'id': 4, 'name': 'Hydrating Mask', 'price': 15.00, 'image': 'images/Hydratingfacemask.jpg', 'desc': 'Deep hydrating facial mask for glowing skin'},
    5: {'id': 5, 'name': 'Glow Serum', 'price': 25.00, 'image': 'images/Serum.jpg', 'desc': 'Luminous glow serum for radiant skin'},
    6: {'id': 6, 'name': 'Unisex Fitness Belt', 'price': 45.00, 'image': 'images/unisexfitnessbelt.jpg', 'desc': 'Premium fitness belt for all body types'},
    7: {'id': 7, 'name': 'Natural Lip Balm', 'price': 12.00, 'image': 'images/lipbalm.jpg', 'desc': 'Natural and moisturizing lip balm'},
    8: {'id': 8, 'name': 'Trycone Foot Cream', 'price': 10.00, 'image': 'images/tryconefootcream.jpg', 'desc': 'Soothing foot cream for soft feet'},
    9: {'id': 9, 'name': 'Colorful Lenses', 'price': 12.00, 'image': 'images/lenses.png', 'desc': 'Soft synthetic lenses for a vibrant look'},
    10: {'id': 10, 'name': '3D Mink Lashes', 'price': 8.00, 'image': 'images/lashes.png', 'desc': 'Reusable lightweight lashes perfect for any occasion'},
    11: {'id': 11, 'name': 'Skin Glow Cream', 'price': 18.00, 'image': 'images/olay.png', 'desc': 'Even skin tone with deep hydration for that Extraglow'},
    12: {'id': 12, 'name': 'Curve Butt Cream', 'price': 25.00, 'image': 'images/curve-butt.png', 'desc': 'Firming and shaping cream. See results in 4 weeks'},
}

DELIVERY_COST = 5.00


def home(request):
    return render(request, 'home.html')


def products(request):
    """Display all available products"""
    return render(request, 'products.html', {'products': PRODUCTS.values()})


def add_to_cart(request, product_id):
    """Add a product to the cart"""
    if product_id not in PRODUCTS:
        return redirect('products')
    
    # Initialize cart in session if it doesn't exist
    if 'cart' not in request.session:
        request.session['cart'] = {}
    
    cart = request.session['cart']
    product_id_str = str(product_id)
    
    # Add or increment quantity
    if product_id_str in cart:
        cart[product_id_str]['qty'] += 1
    else:
        product = PRODUCTS[product_id]
        cart[product_id_str] = {
            'id': product['id'],
            'name': product['name'],
            'price': product['price'],
            'image': product['image'],
            'desc': product['desc'],
            'qty': 1
        }
    
    request.session.modified = True
    return redirect('cart')


def cart(request):
    """Display cart items and calculate totals"""
    cart_dict = request.session.get('cart', {})
    cart_items = list(cart_dict.values())
    
    # Add subtotal to each item
    for item in cart_items:
        item['subtotal'] = item['price'] * item['qty']
    
    # Calculate totals
    total = sum(item['subtotal'] for item in cart_items)
    grand_total = total + DELIVERY_COST
    
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
        'grand_total': grand_total,
        'delivery_cost': DELIVERY_COST,
    })


def remove_from_cart(request, product_id):
    """Remove a product from the cart"""
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        del cart[product_id_str]
        request.session['cart'] = cart
        request.session.modified = True
    
    return redirect('cart')


def payment(request):
    """Process payment"""
    if request.method == 'POST':
        method = request.POST.get('method')
        
        # Clear cart after successful payment
        request.session['cart'] = {}
        request.session.modified = True
        
        return render(request, 'payment_success.html', {
            'method': method
        })
    
    return redirect('cart')


def payment_success(request):
    """Display payment success page"""
    return render(request, 'payment_success.html')

