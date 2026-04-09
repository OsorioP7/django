from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto

def home(request):
    return render(request, 'productos/index.html')

# READ (ver lista)
def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'productos/lista.html', {'productos': productos})

# CREATE
def crear_producto(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        precio = request.POST['precio']
        descripcion = request.POST['descripcion']

        Producto.objects.create(
            nombre=nombre,
            precio=precio,
            descripcion=descripcion
        )
        return redirect('lista_productos')

    return render(request, 'productos/crear.html')

# UPDATE
def editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        producto.nombre = request.POST['nombre']
        producto.precio = request.POST['precio']
        producto.descripcion = request.POST['descripcion']
        producto.save()
        return redirect('lista_productos')

    return render(request, 'productos/editar.html', {'producto': producto})

# DELETE
def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        producto.delete()
        return redirect('lista_productos')

    return render(request, 'productos/eliminar.html', {'producto': producto})
