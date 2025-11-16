# armazena perfis salvos em memória
PERFIS_SALVOS = []

# salva um perfil substituindo o anterior
def salvar_perfil(perfil_dict):
    PERFIS_SALVOS.clear()
    PERFIS_SALVOS.append(perfil_dict)

# retorna os perfis salvos
def carregar_perfis():
    return PERFIS_SALVOS