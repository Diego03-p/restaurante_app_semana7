# Se importa el decorador dataclass
from dataclasses import dataclass

# Clase que representa un cliente del restaurante
@dataclass
class Cliente:
    nombre: str
    correo: str
    id_cliente: int