from django.shortcuts import render, redirect, get_object_or_404
from .models import Time

def lista_times(request):
    times = Time.objects.all()
    return render(request, 'times/pagina1.html', {'times': times})

def criar_time(request):
    if request.method == 'POST':
        Time.objects.create(
            nome=request.POST['nome'],
            cidade=request.POST['cidade'],
            fundacao=request.POST['fundacao']
        )
        return redirect('lista_times')
    return render(request, 'times/criar.html')


def editar_time(request, id):
    time = get_object_or_404(Time, id=id)

    if request.method == 'POST':
        time.nome = request.POST['nome']
        time.cidade = request.POST['cidade']
        time.fundacao = request.POST['fundacao']
        time.save()
        return redirect('lista_times')

    return render(request, 'times/editar.html', {'time': time})


def excluir_time(request, id):
    time = get_object_or_404(Time, id=id)
    time.delete()
    return redirect('lista_times')