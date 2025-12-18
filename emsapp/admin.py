from django.contrib import admin
from emsapp.models import empolyee,Profile

# Register your models here.
class emp(admin.ModelAdmin):
    emp_data = ['eno','ename','esalary','eaddress','ephoto','user']
admin.site.register(empolyee,emp),
admin.site.register(Profile)


