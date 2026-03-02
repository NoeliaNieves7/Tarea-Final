from django.shortcuts import render

def mostrar_datos(request):
    datos = {
        'nombre': 'Noelia',
        'edad': 25,
        'ciudad': 'La Paz'
    }
    return render(request, 'mitemplate.html', datos)


