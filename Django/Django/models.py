from django.db import models


class Salesperson(models.Model):
    first_name = models.CharField(max_length = 50)
    last_name = models.CharField(max_length = 50)


class Customer(models.Model):
    last_name = models.CharField(max_length = 50)
    first_name = models.CharField(max_length = 50)
    phone_number = models.CharField(max_length = 20)
    address = models.CharField(max_length = 100)
    city = models.CharField(max_length = 50)
    province = models.CharField(max_length = 50)
    country = models.CharField(max_length = 50)
    postal_code = models.CharField(max_length = 20)


class Car(models.Model):
    serial_number = models.CharField(max_length = 50)
    make = models.CharField(max_length = 50)
    model = models.CharField(max_length = 50)
    colour = models.CharField(max_length = 30)
    year = models.IntegerField()
    for_sale = models.BooleanField()


class SalesInvoice(models.Model):
    invoice_number = models.CharField(max_length = 50)
    date = models.DateField()
    car = models.ForeignKey(Car, on_delete = models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete = models.CASCADE)
    salesperson = models.ForeignKey(Salesperson, on_delete = models.CASCADE)


class Mechanic(models.Model):
    first_name = models.CharField(max_length = 50)
    last_name = models.CharField(max_length = 50)


class Service(models.Model):
    service_name = models.CharField(max_length = 100)
    hourly_rate = models.DecimalField(max_digits = 10, decimal_places = 2)


class ServiceTicket(models.Model):
    ticket_number = models.CharField(max_length = 50)
    date_received = models.DateField()
    comments = models.TextField()
    date_returned = models.DateField(null = True, blank = True)
    car = models.ForeignKey(Car, on_delete = models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete = models.CASCADE)


class ServiceMechanic(models.Model):
    service_ticket = models.ForeignKey(ServiceTicket, on_delete = models.CASCADE)
    service = models.ForeignKey(Service, on_delete = models.CASCADE)
    mechanic = models.ForeignKey(Mechanic, on_delete = models.CASCADE)
    hours = models.DecimalField(max_digits = 5, decimal_places = 2)
    comment = models.TextField()
    rate = models.DecimalField(max_digits = 10, decimal_places = 2)


class Parts(models.Model):
    part_number = models.CharField(max_length = 50)
    description = models.TextField()
    purchase_price = models.DecimalField(max_digits = 10, decimal_places = 2)
    retail_price = models.DecimalField(max_digits = 10, decimal_places = 2)


class PartsUsed(models.Model):
    part = models.ForeignKey(Parts, on_delete = models.CASCADE)
    service_ticket = models.ForeignKey(ServiceTicket, on_delete = models.CASCADE)
    number_used = models.IntegerField()
    price = models.DecimalField(max_digits = 10, decimal_places = 2)