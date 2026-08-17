from django.shortcuts import render, redirect
# Create your views here.

from rest_framework import viewsets, status
from rest_framework.response import Response

from pedidos.dao.cafedao import ProductoDAO, PedidoDAO
from pedidos.serializers import ProductoSerializer, PedidoSerializer

# ===========================================
#   1. VISTAS WEB (HTML)                      
# ===========================================

def menu_view(request):
    """Muestra el catalogo del menu al cliente utilizando el DAO"""
    productos= ProductoDAO.obtener_disponibles()
    return render(request,'mainvsita/menu.html',{'productos':productos})

def cocina_view(request):
    """Muestra las comandas al Barista/ Cocina utilizando el DAO"""
    pedidos = PedidoDAO.obtener_todos()
    return render(request,'mainvsita/menu.html',{'pedidos':pedidos})

def crear_pedido_action(request):
    """Procesa el formulario web de un nuevo pedido"""
    if request.method == 'POST':
        cliente_nombre= request.POST.get('cliente_nombre')
        producto_id= request.POST.get('producto_id')
        PedidoDAO.crear_pedido_con_producto(cliente_nombre,producto_id)
    return redirect ('cocina')

# ===========================================
#   2. VISTAS API REST (JSON)                      
# ===========================================

class ProductoViewSet(viewsets.ViewSet):
    def list(self,request):
        productos= ProductoDAO.obtener_todos()
        serializer= ProductoSerializer(productos, many=True)
        return Response(serializer.data)

class ProductoViewSet(viewsets.ViewSet):
    def list (self,request):
        pedidos=PedidoDAO.obtener_todos()
        serializer=PedidoSerializer(pedidos,many=True)
        return Response(serializer.data)
    