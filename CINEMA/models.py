from django.db import models

# Create your models here.
class Kino(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField()
    avatar = models.ImageField(upload_to='image_avatar',blank=True,null=True)
    
    class Meta:
        verbose_name = 'Kino'
        verbose_name_plural = 'Kinolar'
    def __str__(self):
        return self.name
    
    
class Chipta(models.Model):
    price = models.DecimalField(max_digits=20,decimal_places=2) 
    kino = models.ForeignKey(Kino,on_delete=models.CASCADE)     
    
    
    class Meta:
        verbose_name = 'Chipta'
        verbose_name_plural = 'Chiptalar'
        
    def __str__(self):
        return self.price
    
    