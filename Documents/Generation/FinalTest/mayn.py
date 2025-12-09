import json
import requests

url = 'https://api-colombia.com/api/v1/Department'
def dish_fetch(num: int):
    url_detalle = f"{url}/{num}"
    response = requests.get(url_detalle)
    return response.json()

def main():
    print ("Busqueda de platos por capital")
    response_todos = requests.get(url)
    lista_departamentos = response_todos.json()
    
    usuario = input("Ingrese el Nombre de la capital: ")
    capital_buscada = usuario.lower()
    id_capital = None

    for depto in lista_departamentos:
        capital_en_api = depto.get('capital', {}).get('name', '').lower()
        
        if capital_en_api == capital_buscada:
            id_capital = depto.get('id')
            break 

    if id_capital:
        
        print(f"\nBuscando detalle de la capital '{usuario}'...")
        detalle_depto = dish_fetch(id_capital)

        print(f"✅ DETALLE DEL DEPARTAMENTO ENCONTRADO:")
        print(f"   Departamento: {detalle_depto['name']}")
        print(f"   Capital: {usuario.upper()}")
        print(f"   ID: {detalle_depto['id']}")
        print("------------------------------------")
    else:
        print(f"❌ Error: No se encontró la capital '{usuario}' o el nombre es incorrecto.")


if __name__ == "__main__":
    main()