from cassandra.cluster import Cluster

cluster = Cluster(['127.0.0.1'])
session = cluster.connect('imdb')

# Obtener todas las películas con su cantidad de actores
query = "SELECT id, titulo, fecha_estreno, actores FROM peliculas"
rows = session.execute(query)

# Crear una lista con todas las películas
peliculas = []
for row in rows:
    peliculas.append({
        'id': row.id,
        'titulo': row.titulo,
        'fecha': row.fecha_estreno,
        'cantidad': len(row.actores) if row.actores else 0,
        'actores': row.actores
    })

# Ordenar por cantidad de actores (de mayor a menor)
peliculas_ordenadas = sorted(peliculas, key=lambda x: x['cantidad'], reverse=True)

print("🎬 TOP 5 PELÍCULAS CON MÁS ACTORES:")
print("="*60)

for i, p in enumerate(peliculas_ordenadas[:5], 1):
    print(f"\n{i}. 🏆 {p['cantidad']} actores")
    print(f"   🎬 Título: {p['titulo'] if p['titulo'] else '¡NO TIENE TÍTULO EN BD!'}")
    print(f"   📅 Fecha: {p['fecha']}")
    if p['actores']:
        print("   👥 Actores:")
        for nombre in list(p['actores'].values())[:3]:  # Solo primeros 3
            print(f"      • {nombre}")
        if len(p['actores']) > 3:
            print(f"      • ... y {len(p['actores'])-3} más")

print("\n" + "="*60)
print("✅ VERIFICACIÓN COMPLETA")

cluster.shutdown()