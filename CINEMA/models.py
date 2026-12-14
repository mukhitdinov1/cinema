from django.db import models

# Create your models here.
class Kino(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField()
    avatar = models.ImageField(upload_to='image_avatar',blank=True,null=True)
    description = models.TextField(blank=True,default='')
    price = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    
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
    
class Application(models.Model):
    client_name = models.CharField(max_length=100)
    phone_number = models.IntegerField(default=0,help_text='998958794136')
    kino = models.ForeignKey(Kino,on_delete=models.SET_NULL,null=True)
    comment =  models.TextField()
    time = models.DateTimeField(auto_now_add=True,null=True)
    
    def __str__(self):
        return f'{self.client_name} - {self.phone_number}'    