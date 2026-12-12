from .read_sheet import get_data
from geocode import geocode_addresses
from generate_map import generate_map

print("Lendo planilha...")

df = get_data()

print("Gerando coordenadas...")

df = geocode_addresses(df)

print("Gerando mapa...")

mapa = generate_map(df)

mapa.save("output/mapa.html")

print("Mapa criado!")
