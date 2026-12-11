from django.shortcuts import redirect, render

from .models import Dato


# R · Leer: muestra todos los datos de la tabla
def lista(request):
    datos = Dato.objects.all()
    contexto = {
        "datos": datos,
        "total": datos.count(),
    }
    return render(request, "InventarioBD/lista.html", contexto)

# C · Crear: muestra el formulario y, al enviarlo, guarda un dato nuevo
def crear(request):
    if request.method == "POST":
        Dato.objects.create(
            nombre=request.POST["nombre"],
            valor=request.POST["valor"],
            stock=request.POST["stock"]
        )
        return redirect("lista")
    return render(request, "InventarioBD/crear.html")

# U · Actualizar: muestra el formulario con el dato y, al enviarlo, guarda los cambios
def editar(request, id):
    dato = Dato.objects.get(id=id)
    if request.method == "POST":
        dato.nombre = request.POST["nombre"]
        dato.valor = request.POST["valor"]
        dato.stock = request.POST["stock"]
        dato.save()
        return redirect("lista")
    return render(request, "InventarioBD/editar.html", {"dato": dato}) 


# D · Eliminar: pide confirmación y, al confirmar, borra el dato
def eliminar(request, id):
    dato = Dato.objects.get(id=id)
    if request.method == "POST":
        dato.delete()
        return redirect("lista")
    return render(request, "InventarioBD/eliminar.html", {"dato": dato})

