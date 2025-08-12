from django.shortcuts import render
from django.http import HttpResponse
from tasks.forms import TaskModelForm
from tasks.models import Employee,Task
# Create your views here.
def manager_dashboard(request):
    return render(request,"dashboard/manager-dashboard.html")


def user_dashboard(request):
    return render(request,"dashboard/user-dashboard.html")

def test(request):
    context = {
        "names":['Edward Newgate','sentomaru','kuma','garp']
    }
    return render(request,"test.html",context)


def crearte_task(request):
    #employee = Employee.objects.all()
    #form = TaskForm( employee = employee)
    form = TaskModelForm()

    if request.method == "POST":
        form = TaskModelForm(request.POST)
        ''',employee = employee'''
        if form.is_valid():
            '''for django model form'''
            form.save()
            return render(request,'tskform.html',{"form":form,"massage":"task added successfully"})
            '''for django form daata'''
            # data = form.cleaned_data
            # title = data.get('title')
            # description = data.get('description')
            # due_date = data.get('due_date')
            # assigned_to = data.get('assigned_to')

            # task = Task.objects.create(
            #     title  = title ,description = description, due_date = due_date
            # )

            # for emp_id  in assigned_to:
            #     employee = Employee.objects.get(id = emp_id)
            #     task.assinged_to.add(employee)
            # return HttpResponse("Task Added Successfully")
 
    context = {"form": form}
    return render(request,'tskform.html',context)