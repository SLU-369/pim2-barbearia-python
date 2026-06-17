# reativacao.py
# Calcula dias sem visita e classifica cada cliente

from datetime import date

def calcular_dias_sem_visita(ultima_visita):
    data_visita = date.fromisoformat(ultima_visita)
    data_hoje = date.today()
    diferenca = data_hoje - data_visita
    return diferenca.days

def classificar_cliente(dias):
    if dias <= 30:
        return "ativo"
    elif dias <= 60:
        return "em risco"
    else:
        return "inativo"

def analisar_clientes(clientes):
    resultado = []
    for cliente in clientes:
        dias = calcular_dias_sem_visita(cliente["ultima_visita"])
        status = classificar_cliente(dias)
        resultado.append({
            "nome": cliente["nome"],
            "telefone": cliente["telefone"],
            "dias_sem_visita": dias,
            "status": status
        })
    return resultado