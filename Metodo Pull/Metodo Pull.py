# Método Pull - Producción bajo demanda
from __future__ import annotations

class SistemaPull:
    """Sistema simple de inventario bajo demanda (pull)."""

    def __init__(self, inventario_inicial: int = 2) -> None:
        if inventario_inicial < 0:
            raise ValueError("El inventario inicial no puede ser negativo.")
        self.inventario: int = inventario_inicial

    def recibir_pedido(self, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad del pedido debe ser un entero positivo.")

        print(f"\nCliente solicita {cantidad} producto{'s' if cantidad != 1 else ''}.")
        if cantidad <= self.inventario:
            print("Hay suficiente inventario. Entregando pedido...")
            self.inventario -= cantidad
        else:
            falta = cantidad - self.inventario
            print(f"No hay suficiente. Faltan {falta} unidad{'es' if falta != 1 else ''}.")
            print("Produciendo lo necesario...")
            self.producir(falta)
            self.inventario -= cantidad

        print(f"Pedido entregado. Inventario actual: {self.inventario}")

    def producir(self, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad a producir debe ser positiva.")
        print(f"Fabricando {cantidad} unidad{'es' if cantidad != 1 else ''}...")
        self.inventario += cantidad
        print("Producción completada.")

if __name__ == "__main__":
    # --- Simulación del sistema Pull ---
    sistema = SistemaPull(inventario_inicial=2)
    # Llegan pedidos de clientes
    sistema.recibir_pedido(1)
    sistema.recibir_pedido(3)
    sistema.recibir_pedido(2)
