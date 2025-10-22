
import requests
import time
import os


def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")


class Colores:
    AZUL = "\033[94m"
    VERDE = "\033[92m"
    AMARILLO = "\033[93m"
    ROJO = "\033[91m"
    RESET = "\033[0m"
    NEGRITA = "\033[1m"


# 🌤️ 
TRADUCCIONES = {
    "Sunny": "Soleado",
    "Clear": "Despejado",
    "Partly cloudy": "Parcialmente nublado",
    "Cloudy": "Nublado",
    "Overcast": "nublado",
    "Mist": "Neblina",
    "Patchy rain nearby": "Lluvia ligera cercana",
    "Light rain": "Lluvia ligera",
    "Moderate rain": "Lluvia moderada",
    "fuerte lluvia": "Lluvia fuerte",
    "Light drizzle": "Llovizna ligera",
    "Heavy drizzle": "Llovizna intensa",
    "Tormenta Electrica": "Tormenta eléctrica",
    "Snow": "Nieve",
    "Fog": "Niebla",
    "Patchy light rain": "Lluvia ligera intermitente",
    "Patchy light drizzle": "Llovizna ligera intermitente",
    "Light rain shower": "Chubascos ligeros",
    "Moderate rain shower": "Chubascos moderados",
    "Heavy rain shower": "Chubascos fuertes",
    "Light sleet": "Aguanieve ligera",
    "Light snow": "Nevada ligera",
    "Moderate snow": "Nevada moderada",
    "Heavy snow": "Nevada fuerte"
}


# 🌍 
def mostrar_clima():
    while True:
        limpiar_pantalla()
        print(f"{Colores.AZUL}{Colores.NEGRITA}=== CONSULTA DEL CLIMA ==={Colores.RESET}")
        print(f"{Colores.VERDE}Usando la librería 'requests' para obtener datos en tiempo real.{Colores.RESET}")
        print()

        ciudad = input(f"{Colores.AMARILLO}Ingresa el nombre de una ciudad (o escribe 'salir' para terminar): {Colores.RESET}")

        if ciudad.lower() == "salir":
            print(f"\n{Colores.AZUL}Gracias por usar el programa. ¡Hasta pronto! 👋{Colores.RESET}")
            break

        url = f"https://wttr.in/{ciudad}?format=j1"

        print(f"\n{Colores.AZUL}Consultando el clima de {ciudad}...{Colores.RESET}")
        time.sleep(1.5)

        try:
            respuesta = requests.get(url)
            respuesta.raise_for_status()
            datos = respuesta.json()

            clima_actual = datos["current_condition"][0]
            temperatura = clima_actual["temp_C"]
            descripcion = clima_actual["weatherDesc"][0]["value"]
            humedad = clima_actual["humidity"]
            viento = clima_actual["windspeedKmph"]

           
            descripcion_es = TRADUCCIONES.get(descripcion, descripcion)

            limpiar_pantalla()
            print(f"{Colores.NEGRITA}🌎 Resultados del clima en {ciudad.upper()}:{Colores.RESET}\n")
            print(f"{Colores.VERDE}Temperatura actual: {Colores.RESET}{temperatura}°C")
            print(f"{Colores.VERDE}Condición del clima: {Colores.RESET}{descripcion_es}")
            print(f"{Colores.VERDE}Humedad: {Colores.RESET}{humedad}%")
            print(f"{Colores.VERDE}Velocidad del viento: {Colores.RESET}{viento} km/h")
            print(f"\n{Colores.AZUL}Datos obtenidos desde wttr.in usando la librería 'requests'.{Colores.RESET}")

        except Exception as e:
            print(f"{Colores.ROJO}⚠️ Ocurrió un error al obtener el clima: {e}{Colores.RESET}")

        print()
        input(f"{Colores.AMARILLO}Presiona ENTER para consultar otra ciudad...{Colores.RESET}")


if __name__ == "__main__":
    limpiar_pantalla()
    mostrar_clima()
