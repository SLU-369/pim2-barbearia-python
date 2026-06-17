# mensagens.py
# Gera mensagens personalizadas para clientes inativos

def gerar_mensagem(nome, dias):
    if dias <= 60:
        mensagem = (
            f"Oi {nome}, tudo bem? "
            f"Faz {dias} dias que a gente nao te ve por aqui na Barbearia Mr. Magno. "
            f"Que tal agendar um horario essa semana? "
            f"Chama a gente no WhatsApp e garante o seu!"
        )
    else:
        mensagem = (
            f"Oi {nome}! "
            f"Sentimos sua falta na Barbearia Mr. Magno. "
            f"Ja faz {dias} dias desde sua ultima visita. "
            f"Que tal dar um up no visual? "
            f"Temos horarios disponiveis e estamos esperando voce. "
            f"Chama a gente!"
        )
    return mensagem

def gerar_lista_mensagens(clientes_analisados):
    inativos = []
    for cliente in clientes_analisados:
        if cliente["status"] in ["em risco", "inativo"]:
            mensagem = gerar_mensagem(
                cliente["nome"],
                cliente["dias_sem_visita"]
            )
            inativos.append({
                "nome": cliente["nome"],
                "telefone": cliente["telefone"],
                "status": cliente["status"],
                "dias_sem_visita": cliente["dias_sem_visita"],
                "mensagem": mensagem
            })
    return inativos