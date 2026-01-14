from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=100)
    # employee_id = models.CharField(max_length=10, unique=True,auto_created=True)
    address = models.CharField(max_length=200,null=True,blank=True)
    phone = models.BigIntegerField()
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)
    
    def save_qr_code(self):
        qr_code = generate_qr_code(self.employee_id)
        self.qr_code.save('qr_code.png', qr_code)
    
    def __str__(self):
        return self.name
    

class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
