from django.shortcuts import render, redirect
from emsapp.models import empolyee, Profile
from emsapp.forms import employeeform
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponse
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def is_manager(user):
    if user.groups.filter(name='Manager').exists():
        return redirect('/employee')
    else:
         return redirect('/employee-profile')




@login_required
@user_passes_test(is_manager)
def employee_views(request):
    emp_data = empolyee.objects.all()
    return render(request, 'emsapp/index.html', {'empdata': emp_data})

@login_required
@user_passes_test(is_manager)
def delete_views(request, id):
    if request.method == 'POST':
        employee = get_object_or_404(empolyee, id=id)
        employee.delete()
    return redirect('/employee')

@login_required
@user_passes_test(is_manager)
def create(request):
    if request.method == 'POST':
        form = employeeform(request.POST, request.FILES)
        if form.is_valid():
            emp = form.save(commit=False)
            emp.user = request.user
            emp.save()
            return redirect('/employee')
    else:
        form = employeeform()
    return render(request, 'emsapp/forms.html', {'form': form})

@login_required
@user_passes_test(is_manager)
def update(request, id):
    emp_data = empolyee.objects.get(id=id)
    if request.method == 'POST':
        form = employeeform(request.POST, request.FILES, instance=emp_data)
        if form.is_valid():
            form.save()
            return redirect('/employee')
        else:
            form = employeeform(instance=emp_data)

    return render(request, 'emsapp/update.html', {'form': form, 'employee': emp_data })


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user is not None:
            login(request, user)

            if user.groups.filter(name='Manager').exists():
                return redirect('/employee')
            else:
                return redirect('/my-profile')

        return render(request, 'emsapp/login.html', {'error': 'Invalid credentials'})

    return render(request, 'emsapp/login.html')


@login_required
def my_profile(request):
    if request.user.groups.filter(name='Manager').exists():
        return redirect('/employee')
    emp = empolyee.objects.filter(user=request.user).first()
    return render(request,'emsapp/my_profile.html',{'emp': emp})


def logoutuser(request):
    logout(request)
    return redirect('/login')

@login_required
@user_passes_test(is_manager)
def empolyee_search(request):
    search_obj = request.GET.get('search')
    employees = empolyee.objects.filter(ename__icontains=search_obj)
    return render(request, 'emsapp/index.html', {'empdata': employees})

@login_required
def employee_pdf(request):
    emp = empolyee.objects.filter(user=request.user).first()

    if not emp:
        return HttpResponse("No employee record found")

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="employee_profile.pdf"'

    p = canvas.Canvas(response, pagesize=A4)
    width, height = A4

    p.setFont("Helvetica-Bold", 18)
    p.drawCentredString(width / 2, height - 50, "Employee Profile")

    p.setFont("Helvetica", 12)
    y = height - 100

    p.drawString(50, y, f"Employee ID : {emp.eno}")
    y -= 30
    p.drawString(50, y, f"Name        : {emp.ename}")
    y -= 30
    p.drawString(50, y, f"Salary      : {emp.esalary}")
    y -= 30
    p.drawString(50, y, f"Address     : {emp.eaddress}")

    if emp.ephoto:
        try:
            p.drawImage(emp.ephoto.path, 350, height - 250, width=120, height=150)
        except:
            pass

    p.showPage()
    p.save()

    return response
