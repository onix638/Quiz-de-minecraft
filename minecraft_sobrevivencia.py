CORACOES_MAXIMOS = 10.0

DIMENSOES = {
    "1": {
        "nome": "Overworld",
        "etapa1": {
            "texto": "Um Creeper apareceu fazendo 'Tssssss...' bem perto de você!",
            "opcoes": {
                "a": ("Fugir do Creeper", 0.0, "Você correu a tempo e não sofreu dano."),
                "b": ("Atacar o Creeper de frente", -2.0, "Você acertou, mas o recuo da explosão pegou parte da sua vida."),
                "c": ("Ficar parado esperando explodir", -3.5, "A explosão do Creeper pegou em cheio."),
            },
        },
        "etapa2": {
            "texto": "Você abriu o inventário. Qual item vai usar agora?",
            "opcoes": {
                "a": ("Maçã Dourada", 2.0, "Você comeu a Maçã Dourada."),
                "b": ("Bife Assado", 4.0, "Você comeu o Bife Assado."),
                "c": ("Guardar comida na mochila", 0.0, "Você guardou os itens na mochila."),
            },
        },
        "etapa3": {
            "texto": "Anoiteceu! Um Esqueleto puxou o arco e vai disparar flechas em você!",
            "opcoes": {
                "a": ("Desviar das flechas", 0.0, "Você desviou das flechas sem sofrer dano."),
                "b": ("Avançar sem cobertura", -4.5, "As flechas acertaram em cheio durante a noite."),
                "c": ("Trocar de item na mão em vez de se mover", -2.5, "Você perdeu tempo e levou uma flechada."),
            },
        },
    },
    "2": {
        "nome": "Nether",
        "etapa1": {
            "texto": "Um Ghast flutuando sobre a lava prepara uma bola de fogo na sua direção!",
            "opcoes": {
                "a": ("Desviar da bola de fogo", 0.0, "Você desviou no reflexo e não sofreu dano."),
                "b": ("Ficar sobre a borda da lava", -3.0, "O calor e o impacto atingiram você."),
                "c": ("Tentar rebater sem recuar", -2.0, "O impacto pegou em você antes do recuo."),
            },
        },
        "etapa2": {
            "texto": "Você encontrou provisões no Nether. O que fazer?",
            "opcoes": {
                "a": ("Comer Maçã Dourada", 2.0, "Você recuperou vida com a Maçã Dourada."),
                "b": ("Comer Bife Assado", 4.0, "Você recuperou vida com o Bife Assado."),
                "c": ("Guardar tudo para depois", 0.0, "Você guardou suas provisões."),
            },
        },
        "etapa3": {
            "texto": "Um Piglin Bruto avançou com um machado pesado!",
            "opcoes": {
                "a": ("Desviar e manter distância", 0.0, "Você desviou do golpe sem sofrer dano."),
                "b": ("Trocar golpes de perto", -4.5, "O machado do Piglin Bruto acertou pesado."),
                "c": ("Virar as costas devagar", -3.0, "Você levou um golpe pelas costas."),
            },
        },
    },
    "3": {
        "nome": "Aether",
        "etapa1": {
            "texto": "Um Zephyr soprou uma rajada forte perto de um abismo celestial!",
            "opcoes": {
                "a": ("Fugir para abrigo firme", 0.0, "Você fugiu da rajada em segurança sem dano."),
                "b": ("Enfrentar o vento na beirada", -2.5, "A rajada jogou você contra as pedras."),
                "c": ("Permanecer exposto no céu aberto", -3.0, "O vento forte atingiu você em cheio."),
            },
        },
        "etapa2": {
            "texto": "Hora de conferir seus suprimentos nas ilhas do Aether:",
            "opcoes": {
                "a": ("Comer Maçã Dourada", 2.0, "Você comeu a Maçã Dourada."),
                "b": ("Comer Bife Assado", 4.0, "Você comeu o Bife Assado."),
                "c": ("Não comer nada agora", 0.0, "Você manteve sua comida guardada."),
            },
        },
        "etapa3": {
            "texto": "Uma Valkyrie apontou a lança para você!",
            "opcoes": {
                "a": ("Desviar do ataque da lança", 0.0, "Você desviou da estocada sem sofrer dano."),
                "b": ("Avançar direto na lança", -4.0, "A lança atingiu você durante o avanço."),
                "c": ("Esperar parado o golpe", -2.5, "O golpe acertou você sem defesa."),
            },
        },
    },
    "4": {
        "nome": "The End",
        "etapa1": {
            "texto": "Um Enderman surgiu bem à sua frente no vazio do End!",
            "opcoes": {
                "a": ("Olhar nos olhos do Enderman", 0.0, "Você olhou nos olhos do Enderman e ele ficou paradão, sem dano!"),
                "b": ("Tentar fugir do Enderman", -999.0, "O Enderman é rápido demais e alcançou você!"),
                "c": ("Atacar o Enderman de perto", -3.0, "O Enderman contra-atacou rápido no combate."),
            },
        },
        "etapa2": {
            "texto": "Antes de encarar o próximo desafio do End, o que fazer com seu inventário?",
            "opcoes": {
                "a": ("Comer Maçã Dourada", 2.0, "Você comeu a Maçã Dourada."),
                "b": ("Comer Bife Assado", 4.0, "Você comeu o Bife Assado."),
                "c": ("Guardar comida na mochila", 0.0, "Você guardou a comida na mochila."),
            },
        },
        "etapa3": {
            "texto": "O Dragão do End passou rasante soltando seu sopro!",
            "opcoes": {
                "a": ("Desviar do sopro do Dragão", 0.0, "Você desviou a tempo sem sofrer dano."),
                "b": ("Ficar na linha do sopro", -4.5, "O sopro do Dragão atingiu você em cheio."),
                "c": ("Correr em linha reta sem desviar", -2.5, "Você foi atingido de raspão."),
            },
        },
    },
}


def mostrar_vida(coracoes):
    vida_exibida = max(0.0, min(CORACOES_MAXIMOS, coracoes))
    pontos = vida_exibida * 2
    print(f"Vida atual: {vida_exibida:.1f} corações ({pontos:.0f} pontos de vida)")


def pedir_opcao(opcoes):
    while True:
        escolha = input("Escolha (a / b / c): ").strip().lower()
        if escolha in opcoes:
            return escolha
        print("Opção inválida. Digite a, b ou c.")


def jogar():
    coracoes = CORACOES_MAXIMOS

    print("=== MINECRAFT SOBREVIVÊNCIA — QUIZ 4 DIMENSÕES ===")
    mostrar_vida(coracoes)
    print("\nEscolha a dimensão:")
    print("1 - Overworld | 2 - Nether | 3 - Aether | 4 - The End")

    while True:
        dim_key = input("Dimensão (1 a 4): ").strip()
        if dim_key in DIMENSOES:
            break
        print("Dimensão inválida. Digite 1, 2, 3 ou 4.")

    dimensao = DIMENSOES[dim_key]
    print(f"\n--- Entrando em: {dimensao['nome']} ---")

    for chave_etapa in ("etapa1", "etapa2", "etapa3"):
        etapa = dimensao[chave_etapa]
        print(f"\n{etapa['texto']}")
        for letra, (rotulo, _, _) in etapa["opcoes"].items():
            print(f"  {letra}) {rotulo}")

        escolha = pedir_opcao(etapa["opcoes"])
        _, delta, mensagem = etapa["opcoes"][escolha]

        if delta > 0:
            coracoes = min(CORACOES_MAXIMOS, coracoes + delta)
        else:
            coracoes = coracoes + delta

        print(mensagem)

        if coracoes <= 0:
            coracoes = 0.0
            mostrar_vida(coracoes)
            print("\nVOCÊ MORREU! Fim de jogo.")
            return

        mostrar_vida(coracoes)

    print(f"\nParabéns! Você sobreviveu ao {dimensao['nome']} com {coracoes:.1f} corações ({coracoes * 2:.0f} pontos de vida)!")


if __name__ == "__main__":
    jogar()
