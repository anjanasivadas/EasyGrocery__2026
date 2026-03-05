from django.db import models

class CategoryDb(models.Model):
    Category_Name = models.CharField(max_length=100, null=True, blank=True)
    Description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to="Category_Images/", null=True, blank=True)  # Field for category image

    def __str__(self):
        return self.Category_Name

class ProductDb(models.Model):
    Category = models.ForeignKey(CategoryDb, on_delete=models.CASCADE)
    Product_Name = models.CharField(max_length=100)
    Price = models.IntegerField()
    Description = models.TextField()
    Product_Image = models.ImageField(upload_to='products/', null=True, blank=True)

    def __str__(self):
        return self.Product_Name
