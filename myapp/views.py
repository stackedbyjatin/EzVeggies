from django.shortcuts import render, redirect
from myapp.models import*
import json
import razorpay
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
# Create your views here.
def contact(request):
    return render(request,'contact.html')
def navbar(request):
    return render(request,'navbar.html')

def sample (request):
    if request.method=="POST":
        x=sam()
        x.title=request.POST.get('t')    
        x.msg=request.POST.get('m')
        x.save()
        return render(request,'sam.html',{'msg':"data successfully added"})
    else:
        return render(request,'sam.html')

def register(request):
    if request.method == "POST":
        em = request.POST.get('em')
        pw = request.POST.get('pw')   
        cpw = request.POST.get('cpw')

        if pw == cpw:
            if userregister.objects.filter(email=em).exists():
                return render(request, 'register.html', {'msg': "Email ID is already registered"})
            else:
                a = userregister()
                a.firstname = request.POST.get('fn')
                a.lastname = request.POST.get('ln')
                a.email = em
                a.password = pw
                a.save()

                # ✅ Redirect to login page with a success message
                return redirect('/login?msg=registered')  # OR use reverse('login') if preferred
        else:
            return render(request, 'register.html', {'msg': "Password and Confirm Password do not match"})
    else:
        return render(request, 'register.html')


def login(request):
    message = request.GET.get('msg')  # Get optional message from URL

    if request.method == "POST":
        em = request.POST.get('e')
        pw = request.POST.get('p')
        data = userregister.objects.filter(email=em, password=pw)

        if data.exists():
            request.session['email'] = em
            products = product.objects.all()
            return render(request, 'Index.html',{'data': products})
        else:
            return render(request, 'login.html', {'msg': 'Invalid Credentials'})
    
    return render(request, 'login.html', {'msg': 'Registration Successful. Please login.'} if message == 'registered' else {})


def addproduct(request):
    if request.method=="POST":
        x=product()
        x.pro_cate=request.POST.get('cat')    
        x.name=request.POST.get('n')    
        x.product=request.POST.get('p')
        x.quantity=request.POST.get('q')
        x.rate=request.POST.get('r')
        x.total=request.POST.get('t')
        x.image=request.FILES.get('img')
        x.save()
        return render(request,'addproduct.html',{'msg':"data successfully added"})
    else:
        return render(request,'addproduct.html')

def sidebar(request):
    return render(request,'sidebar.html')

def allproduct(request):
    data = product.objects.all()

    count = 0
    if 'email' in request.session:
        user = userregister.objects.get(email=request.session['email'])
        count = len(cart.objects.filter(user=user))

    return render(request, 'allproducts.html', {
        'data': data,
        'count': count
    })


def filterproducts(request, name):
    data = product.objects.filter(pro_cate=name)

    count = 0
    if 'email' in request.session:
        user = userregister.objects.get(email=request.session['email'])
        count = len(cart.objects.filter(user=user))

    return render(request, 'allproducts.html', {
        'data': data,
        'active_category': name,
        'count': count
    })

def foot(request):
    return render(request,'footer.html')

def addtocart(request):
    if request.method == "POST":
        print("working")
        user_data = userregister.objects.get(email=request.session['email'])
        user = user_data
        product_id = request.POST.get('product_id')
        pro = product.objects.get(id=product_id)
        cart(user=user, product=pro).save()
        print("--------------work--------------")
        return redirect('/showaddtocart')
    return redirect('/allproducts')



def showaddtocart(request):
    user = userregister.objects.get(email=request.session['email'])
    data = cart.objects.filter(user=user)

    subtotal = sum(item.total_price() for item in data)

    return render(request, 'showaddtocart.html', {
        'data': data,
        'subtotal': subtotal
    })



def removefromcart(request):
    if request.method == "POST":
        cart_id = request.POST.get('cart_id')
        print(card_id)
        cart.objects.filter(id=cart_id).delete()
    return redirect('/showaddtocart')


def updatecart(request):
    if request.method == "POST":
        for key, value in request.POST.items():
            if key == "action":
                action, cart_id = value.split('-')
                item = cart.objects.get(id=cart_id)

                if action == "increase":
                    item.quantity += 1
                elif action == "decrease" and item.quantity > 1:
                    item.quantity -= 1
                item.save()
    return redirect('/showaddtocart')



def removefromcart(request):
    if request.method == "POST":
        cart_id = request.POST.get('cart_id')
        cart.objects.filter(id=cart_id).delete()
    return redirect('/cart')

def clearcart(request):
    user = userregister.objects.get(email=request.session['email'])
    cart.objects.filter(user=user).delete()
    return redirect('/cart')


def Index(request):
    user = userregister.objects.get(email=request.session['email'])
    c=len(cart.objects.filter(user=user))
    data=product.objects.all()
    return render(request,'Index.html',{'data':data,'count':c})


def checkout(request):
    if 'email' not in request.session:
        return redirect('login')
    
    user = userregister.objects.get(email=request.session['email'])
    cart_items = cart.objects.filter(user=user)
    total = sum(item.quantity * item.product.rate for item in cart_items)

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total,
        'user': user,
    })

def save_address(request):
    if request.method == "POST":
        if 'email' not in request.session:
            return redirect('login')

        user = userregister.objects.get(email=request.session['email'])

        # Check if address already exists for this user
        if address.objects.filter(user=user).exists():
            addr = address.objects.get(user=user)
        else:
            addr = address(user=user)

        # Save/Update the address
        addr.email = request.POST.get('email')
        addr.phone = request.POST.get('phone')
        addr.fname = request.POST.get('fname')
        addr.lname = request.POST.get('lname')
        addr.address = request.POST.get('address')
        addr.city = request.POST.get('city')
        addr.state = request.POST.get('state')
        addr.pcode = request.POST.get('pincode')
        addr.save()

        return redirect('checkout')  # Redirect back to checkout instead of rendering
    else:
        return redirect('checkout')



# from django.conf import settings
# from django.shortcuts import render
# from django.http import JsonResponse
# from .models import Payment, userregister, cart

def create_order(request):
    if 'email' not in request.session:
        return redirect('login')

    user = userregister.objects.get(email=request.session['email'])
    cart_items = cart.objects.filter(user=user)

    if not cart_items.exists():
        return redirect('checkout')

    # Calculate total amount
    amount = sum(item.total_price() for item in cart_items)
    delivery_charge = 30
    total_amount = amount + delivery_charge
    razorpay_amount = total_amount * 100  # Razorpay expects amount in paise

    # Create Razorpay order
    order_data = {
        "amount": razorpay_amount,
        "currency": "INR",
        "payment_capture": 1
    }
    
    try:
        order = razorpay_client.order.create(data=order_data)
        
        return render(request, "payment.html", {
            "razorpay_key": settings.RAZORPAY_KEY_ID,
            "amount": razorpay_amount,
            "order_id": order["id"],
            "user": user,
            "cart_items": cart_items,
            "total_amount": total_amount
        })
    except Exception as e:
        return render(request, 'checkout.html', {
            'msg': 'Error creating payment order. Please try again.',
            'cart_items': cart_items,
            'total': amount,
            'user': user,
        })

@csrf_exempt
def save_payment(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            payment_id = data.get("payment_id")
            amount = data.get("amount")
            status = data.get("status")

            if 'email' not in request.session:
                return JsonResponse({"error": "User not logged in"}, status=401)

            user = userregister.objects.get(email=request.session['email'])
            cart_items = cart.objects.filter(user=user)

            # Save payment
            payment = Payment(
                payment_id=payment_id, 
                amount=amount//100,  # Convert back from paise to rupees
                status=status, 
                user=user
            )
            payment.save()

            # Update cart items with payment_id
            for item in cart_items:
                item.payment_id = payment_id
                item.save()

            return JsonResponse({"message": "Payment saved successfully"}, status=200)

        except userregister.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=400)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    return JsonResponse({"error": "Invalid request method"}, status=405)

# Initialize Razorpay Client
razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

DELIVERY_CHARGE = 30  # Optional: move to settings.py





def checkout2(request):
    if 'email' not in request.session:
        return redirect('login')
    
    user = userregister.objects.get(email=request.session['email'])
    cart_items = cart.objects.filter(user=user)
    
    if not cart_items.exists():
        return render(request, 'checkout2.html', {
            'cart_items': None,
            'total': 0,
            'user': user,
            'user_address': None,
        })
    
    total = sum(item.total_price() for item in cart_items)
    
    # Get user's saved address if exists
    user_address = None
    if address.objects.filter(user=user).exists():
        user_address = address.objects.get(user=user)

    return render(request, 'checkout2.html', {
        'cart_items': cart_items,
        'total': total,
        'user': user,
        'user_address': user_address,
    })







# Add a function to handle cash on delivery orders
def place_cod_order(request):
    if request.method == "POST":
        if 'email' not in request.session:
            return redirect('login')

        user = userregister.objects.get(email=request.session['email'])
        cart_items = cart.objects.filter(user=user)

        if not cart_items.exists():
            return redirect('checkout')

        # Check if user has saved address
        if not address.objects.filter(user=user).exists():
            return redirect('checkout')

        # Calculate total
        amount = sum(item.total_price() for item in cart_items)
        delivery_charge = 30
        total_amount = amount + delivery_charge

        # Create a COD payment record
        payment = Payment(
            payment_id=f"COD_{user.id}_{int(time.time())}",
            amount=total_amount,
            status="pending",
            user=user
        )
        payment.save()

        # Update cart items
        for item in cart_items:
            item.payment_id = payment.payment_id
            item.save()

        # You can redirect to a success page here
        return render(request, 'order_success.html', {
            'order_id': payment.payment_id,
            'total': total_amount,
            'payment_method': 'Cash on Delivery'
        })

    return redirect('checkout')

def successful(request):
    return render(request,'successful.html')


def payment_success(request):
    return render(request, 'successful.html')


def Myprofile(request):
    user_data= userregister.objects.get(email=request.session['email'])
    return render(request,'Myprofile.html',{'user':user_data})


def Editprofile(request):
    
    user_data= userregister.objects.get(email=request.session['email'])
    if request.method=='POST':

        user_data.firstname=request.POST.get('fn')
        user_data.lastname=request.POST.get('ln')
        user_data.email=request.POST.get('em')
        user_data.DOB=request.POST.get('date')
        user_data.Pincode=request.POST.get('pin')
        user_data.PhoneNo=request.POST.get('phn')
        user_data.Address=request.POST.get('adr')
        user_data.save()
        return redirect('/Myprofile')
    else:
        return render(request,'Editprofile.html',{'user':user_data})

def Changepassword(request):
    if request.method=="POST":
        o=request.POST.get('old')
        n=request.POST.get('new')
        c=request.POST.get('ori')
        if n==c:
            user_data=userregister.objects.get(email=request.session['email'])
            ori=user_data.password
            if ori==o:
                user_data.password=n
                user_data.save()
                return render(request,'Changepassword.html',{'msg':'Password Successfully Changed'})
            else:            
                return render(request,'Changepassword.html',{'msg':'Invalid Password'})
        else:
            return render(request,'Changepassword.html',{'msg':'Password and Confirm Password'})
    else:         
         return render(request,'Changepassword.html')


def Forgetyourpassword(request):
    if request.method =="POST":
        e=request.POST.get('e')
        user=userregister.objects.filter(email=request.session['email'])
        if len(user)>0:
            pw = user[0] .Password
            subject = " Your EzVeggies Password"
            message = "Welcome to Ezveggies\nYour Password is " + pw
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [e,]
            send_mail(subject, message, email_from, recipient_list)
            msg = "Your Password sent to your respective Email Account, Please check your Email"
            return render(request, 'Forgetyourpassword.html', {'msg': msg})
        else:
            return render(request, 'Forgetyourpassword.html', {'msg': "This Email is not registered"})
    else:
        return render(request, 'Forgetyourpassword.html')