"""
Relaciones y conjuntos.py
***********************************************
Trabajo práctico de informática Teórica       *
Incluye:                                      *
1. Notación de conjuntos y operaciones.       *
2. Relaciones y funciones.                    *
3. Clausuras.                                 *
***********************************************
"""

# ==============================================================
# 1. NOTACIÓN DE CONJUNTOS
# ==============================================================

print("\n" + "="*60)
print(" 1. NOTACIÓN DE CONJUNTOS ")
print("="*60)

# ----------------------------
# 1.1. Notación de conjuntos
# ----------------------------
A = {1,2,3}
print("\n[ Notación de conjuntos ]")
print("Conjunto A:", A)

# Cardinalidad
print("\n[ Cardinalidad ]")
print("Cardinalidad de A:", len(A))

def cardinalidad (conjunto, esperado):
    if len(conjunto) == esperado:
        print(f"✔ Cardinalidad verificada correctamente ({esperado})")
    else:
        print("✘ Error en cardinalidad ")

cardinalidad(A, 3)

# Conjuntos infinitos
print("\n[ Conjuntos infinitos ]")
def ntur():
    n = 1
    while True:
        yield n
        n += 1

gen = ntur()
print("Primeros 5 naturales:", [next(gen) for _ in range(5)])

# Extensión y Compresión
print("\n[ Extensión y Compresión ]")
A = {1,2,3}
B = {x for x in range(1,11) if x % 2 == 0}
print("Conjunto por extensión A:", A)
print("Conjunto por compresión B:", B)


# ==============================================================
# 2. OPERACIONES ENTRE CONJUNTOS
# ==============================================================

print("\n" + "="*60)
print(" 2. OPERACIONES ENTRE CONJUNTOS ")
print("="*60)

A = {1,2,3,4}
B = {3,4,5,6}
U = {1,2,3,4,5,6}

print("\n[ Unión ]", A.union(B))
print("[ Intersección ]", A.intersection(B))
print("[ Diferencia A-B ]", A.difference(B))
print("[ Diferencia simétrica ]", A.symmetric_difference(B))
print("[ Complemento de A ]", U.difference(A))

producto = {(a,b) for a in A for b in B}
print("[ Producto cartesiano A×B ]", producto)


# ==============================================================
# 3. RELACIONES Y FUNCIONES
# ==============================================================

print("\n" + "="*60)
print(" 3. RELACIONES Y FUNCIONES ")
print("="*60)

# ----------------------------
# 3.1. Relaciones
# ----------------------------

A = {1,2,3}

# Reflexiva
reflexiva = {(a,a) for a in A}
def es_reflexiva(A,R): return all((a,a) in R for a in A)

# Simétrica
simetrica = {(1,2),(2,1),(2,3),(3,2)}
def es_simetrica(R): return all(((b,a) in R) for (a,b) in R)

# Antisimétrica
antisimetrica = {(1,2),(2,2)}
def es_antisimetrica(R):
    for (a,b) in R:
        if a!=b and (b,a) in R:
            return False
    return True

# Transitiva
transitiva = {(1,2),(2,3),(1,3)}
def es_transitiva(R):
    return all(((a,c) in R) for (a,b) in R for (x,c) in R if b==x)

print("\n[ Relaciones ]")
print("Reflexiva:", es_reflexiva(A,reflexiva))
print("Simétrica:", es_simetrica(simetrica))
print("Antisimétrica:", es_antisimetrica(antisimetrica))
print("Transitiva:", es_transitiva(transitiva))


# ----------------------------
# 3.2. Funciones
# ----------------------------
print("\n[ Funciones ]")

A = {1,2,3}
B = {2,4,6}
inyec = {x:2*x for x in A}   # f(x)=2x
biyec = {x:x for x in A}     # f(x)=x

def es_inyectiva(f):
    return len(set(f.values())) == len(f.values())

def es_sobreyectiva(f,A,B):
    return set(f.values()) == B

def es_biyectiva(f,A,B):
    return es_inyectiva(f) and es_sobreyectiva(f,A,B)

print("Función inyectiva:", es_inyectiva(inyec))
print("Función sobreyectiva:", es_sobreyectiva(inyec,A,B))
print("Función biyectiva:", es_biyectiva(biyec,A,A))


# ==============================================================
# 4. CLAUSURAS
# ==============================================================

print("\n" + "="*60)
print(" 4. CLAUSURAS ")
print("="*60)

def clra_refle(A,R):
    return R.union({(a,a) for a in A})

def clra_sime(R):
    return R.union({(b,a) for (a,b) in R})

def clra_trans(R):
    nueva = set(R)
    agregado = True
    while agregado:
        agregado = False
        for (a,b) in list(nueva):
            for (x,c) in list(nueva):
                if b==x and (a,c) not in nueva:
                    nueva.add((a,c))
                    agregado = True
    return nueva

print("\n[ Clausuras ]")
print("Clausura Reflexiva:", clra_refle(A,{(1,2)}))
print("Clausura Simétrica:", clra_sime({(1,2)}))
print("Clausura Transitiva:", clra_trans({(1,2),(2,3)}))

# Clausura de Equivalencia
def clausura_equivalencia(A,R):
    return clra_refle(clra_sime(clra_refle(A,R)))

print("Clausura de Equivalencia:", clausura_equivalencia(A,{(1,2)}))

# ==============================================================
# FIN DEL ARCHIVO
# ==============================================================
