from django.db import models

# Create your models here.
class demo(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)


class sam(models.Model):
    title=models.CharField(max_length=1000)
    msg=models.TextField()

class userregister(models.Model):
    firstname=models.CharField(max_length=1000)
    lastname=models.CharField(max_length=1000)
    email=models.EmailField()
    password=models.CharField(max_length=1000)
    Pincode=models.CharField(max_length=5, blank=True, null=True)
    DOB=models.CharField(max_length=20, blank=True, null=True)
    PhoneNo=models.CharField(max_length=20, blank=True, null=True)
    Address=models.CharField(max_length=100, blank=True, null=True)
    

class Cate(models.Model):
    cat = models.CharField(max_length=1000, primary_key=True)

    def __str__(self):
        return self.cat


class product(models.Model):
    pro_cate=models.CharField(max_length=1000)  # ✅ Foreign key to Category
    name = models.CharField(max_length=1000)
    product = models.CharField(max_length=1000)
    quantity = models.FloatField()
    rate = models.FloatField()
    total = models.FloatField()
    image = models.ImageField(blank=True, upload_to="data")

    def __str__(self):
        return self.product

class cart(models.Model):
    user = models.ForeignKey(userregister, on_delete=models.CASCADE)
    product = models.ForeignKey(product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)
    payment_id = models.CharField(max_length=100, null=True , blank=True)

    def __str__(self):
        return f"{self.user.firstname}'s cart -{self.product.product}"

    def total_price(self):
        return float(self.product.rate) * self.quantity    



class address(models.Model):
    user = models.ForeignKey(userregister, on_delete=models.CASCADE) 
    email = models.EmailField()
    phone = models.CharField(max_length=13)
    fname = models.CharField(max_length=1000)
    lname = models.CharField(max_length=1000)
    address = models.CharField(max_length=1000)
    city = models.CharField(max_length=1000)
    state = models.CharField(max_length=1000)
    pcode = models.CharField(max_length=1000)

class Payment(models.Model):
    payment_id = models.CharField(max_length=100)
    amount = models.IntegerField()
    status = models.CharField(max_length=50)
    user = models.ForeignKey(userregister, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.payment_id
