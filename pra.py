import csv
import json

inventario = {"Poncho": 10, "Blusa": 15, "Pantalón": 20, "Zapatos": 5}

def vender(producto, cantidad):
    # 1. Comprobar que el producto existe
    if producto not in inventario:
        print(f"❌ {producto} no existe en el inventario")
        return False
    # 2. Comprobar que hay stock suficiente
    if inventario[producto] < cantidad:
        print(f"❌ Solo quedan {inventario[producto]} de {producto}")
        return False
    # 3. Restar del inventario
    inventario[producto] -= cantidad
    # 4. Registrar la venta en el CSV
    with open("ventas.csv", "a", newline="") as f:
        csv.writer(f).writerow([producto, cantidad])
    print(f"✅ Vendidos {cantidad} {producto}")
    return True

vender("Poncho", 2)
vender("Blusa", 3)
vender("Zapatos", 50)   # falla: no hay stock suficiente
vender("Gorra", 1)      # falla: no existe

# Guardar el inventario en JSON
with open("inventario.json", "w") as f:
    json.dump(inventario, f, indent=2, ensure_ascii=False)

# Volver a cargarlo y mostrarlo
with open("inventario.json", "r") as f:
    datos = json.load(f)
print(datos)


#control de ventas: llega mercacias nuevas y sumas unidades al inventario
def agregar_stock(producto, cantidad):
    if producto in inventario:
        inventario[producto] += cantidad
    else:
        inventario[producto] = cantidad
    print(f"✅ Agregados {cantidad} {producto} al inventario")

agregar_stock("Poncho", 5)
agregar_stock("Gorra", 10)

print(inventario)


