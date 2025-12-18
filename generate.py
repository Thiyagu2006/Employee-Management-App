import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ems.settings')
import django
django.setup()
from emsapp.models import *
from faker import Faker
from random import *
faker=Faker()
def generate(n):
    for i in range(n):
        feno = randint(1,1001)
        fename = faker.name()
        fesalary = randint(1,100)
        feaddress = faker.city()
        employee_record = empolyee.objects.get_or_create(eno=feno, ename=fename, eaddress = feaddress, esalary=
       fesalary)
generate (10)