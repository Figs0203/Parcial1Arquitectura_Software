from django.shortcuts import render
from .models import Flight
from django.shortcuts import redirect
from django.db.models import Avg

def inicio(request):
    return render(request, 'inicio.html')

def registrar_vuelo(request):
    mensaje = ""
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        tipo = request.POST.get("tipo")
        precio = request.POST.get("precio")

        if nombre and tipo and precio:
            try:
                precio = float(precio)
                vuelo = Flight(nombre=nombre, tipo=tipo, precio=precio)
                vuelo.save()
                mensaje = "Vuelo registrado exitosamente."
            except ValueError:
                mensaje = "Precio inválido."
        else:
            mensaje = "Todos los campos son obligatorios."

    return render(request, 'registrar.html', {'mensaje': mensaje})

def listar_vuelos(request):
    vuelos = Flight.objects.all().order_by('precio')
    return render(request, 'listar.html', {'vuelos': vuelos})


def estadisticas(request):
    total_nacionales = Flight.objects.filter(tipo='Nacional').count()
    total_internacionales = Flight.objects.filter(tipo='Internacional').count()

    promedio_nacional = Flight.objects.filter(tipo='Nacional').aggregate(Avg('precio'))['precio__avg']
    promedio_nacional = round(promedio_nacional or 0, 2)

    return render(request, 'estadisticas.html', {
        'total_nacionales': total_nacionales,
        'total_internacionales': total_internacionales,
        'promedio_nacional': promedio_nacional
    })