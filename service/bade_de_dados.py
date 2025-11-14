PERFIS_SALVOS = []

def salvar_perfil(perfil_dict):
    PERFIS_SALVOS.clear()
    PERFIS_SALVOS.append(perfil_dict)

def carregar_perfis():
    return PERFIS_SALVOS