from django.shortcuts import render,redirect
from . forms import StudentForm

# Create your views here.
def Home(request):
    return render(request,'MyApp/index.html')

def stdForm(request):
        if request.method =='POST':
            form=StudentForm(request.POST)
            if form.is_valid():
                form.save()
            return redirect('precious')
        else:
            form = StudentForm()
            context = {'form': form}
        return render(request,'MyApp/stdform.html',context)
        