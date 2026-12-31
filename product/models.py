from django.db import models

# Create your models here.
class Category(models.Model):
    catid = models.IntegerField(primary_key=True)
    catname = models.CharField(max_length=20)
    def __str__(self):
        return self.catname
class Product(models.Model):
    prdno = models.IntegerField(primary_key=True)
    prdname = models.CharField(max_length=50)
    price = models.IntegerField()
    quantity = models.IntegerField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE,null=True)
    picture = models.ImageField(upload_to='image/',null=True)
    desc = models.CharField(max_length=1000,null=True)
    video = models.FileField(upload_to='videos/',null=True)
    def __str__(self):
        return self.prdname