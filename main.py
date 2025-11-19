from pulp import *

# Creamos el problema
model = LpProblem("Apertura_Laboratorio", LpMaximize)

# Definimos las variables de decisión
dias = ["lunes", "martes", "miercoles", "jueves", "viernes"]
turnos = ["manana", "tarde"]
x = LpVariable.dicts("jornada", [(d,t) for d in dias for t in turnos], 0, 1, LpBinary)

# Coeficientes de la función objetivo
c = {
    ("lunes","manana"): 11,
    ("lunes","tarde"): 8,
    ("martes","manana"): 10,
    ("martes","tarde"): 13,
    ("miercoles","manana"): 9,
    ("miercoles","tarde"): 14,
    ("jueves","manana"): 9,
    ("jueves","tarde"): 12,
    ("viernes","manana"): 12,
    ("viernes","tarde"): 14
}

# Función objetivo: Maximizar el número total de jornadas abiertas
model += lpSum([c[key] * x[key] for key in x]), "TotalEstudiantes"

# Restricciones
# 1. El laboratorio debe estar abierto al menos 3 días a la semana
model += lpSum([x[key] for key in x]) == 3, "Tres_jornadas"

# 2. No puede estar abierto en ambos turnos el mismo día
for d in dias:
    model += lpSum([x[(d,t)] for t in turnos]) <= 1, f"Max_1_jornada_por_dia_{d}"

# Al menos una de mañana y una de tarde:
model += lpSum([x[(d,"manana")] for d in dias]) >= 1, "AL_menos_una_de_manana"
model += lpSum([x[(d,"tarde")] for d in dias]) >= 1, "AL_menos_una_de_tarde"

# Resolvemos el problema
model.solve(PULP_CBC_CMD(msg=0))

# Imprimimos los resultados
print("Estado:", LpStatus[model.status])
for key in x:
    if value(x[key]) == 1:
        print(f"Habilitar {key[0].title()} - {key[1].title()} (Estudiantes: {c[key]})")
print("Total estudiantes atendidos:", value(model.objective))

