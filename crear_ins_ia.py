import ia
def crear_instancia_ia(nombre_ia):
    diccionarios_ias = {
        "CatGPT": ia.CatGPT,
        "CowPilot": ia.CowPilot,
        "Crok": ia.Crok,
        "DeepSheep": ia.DeepSheep,
        "Gemibee": ia.Gemibee
    }
    if nombre_ia in diccionarios_ias:
        clase_ia = diccionarios_ias.get(nombre_ia)
        instancia_ia = clase_ia()
        return instancia_ia
    return None