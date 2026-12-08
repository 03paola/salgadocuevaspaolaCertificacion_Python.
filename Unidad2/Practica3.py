def crear_perfil(nc, **datos):
    return {"numero_control": nc, **datos}
perfil1 = crear_perfil("123", nombre="Paola", semestre="tercero", carrera="programacion")
perfil2 = crear_perfil("321", nombre="Ana", semestre="tercero", carrera="programacion")
print(perfil1["numero_control"], perfil1["nombre"], perfil1["semestre"], perfil1["carrera"])
print(perfil2["numero_control"], perfil2["nombre"], perfil2["semestre"], perfil2["carrera"])