#El serializador de pedidos es el 
# encargado de convertir los datos del modelo Pedido
# a formato JSON y vicerversa, facilitanddo la comuniacion entre el backend y el frontend 


from rest_framework import serializers
from pedidos.models import Producto, Pedido

class ProductoSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Producto
        fields = '__all__'

class PedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pedido
        fields = '__all__'

