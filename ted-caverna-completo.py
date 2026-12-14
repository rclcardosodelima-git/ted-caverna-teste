import time

# Estado do jogador e itens coletados ao longo do diário
inventario = {
    "camera": False,
    "gravador": False,
    "pistola": False
}
sanidade = 100

def cena(titulo):
    print("\n" + "=" * 65)
    print(f"  {titulo}")
    print("=" * 65)
    time.sleep(0.8)

def escolher(opcoes):
    while True:
        for chave, texto in opcoes.items():
            print(f"{chave} - {texto}")
        resp = input("\nSua escolha > ").strip()
        if resp in opcoes:
            return resp
        print("Opção inválida. Digite apenas o número correspondente.\n")

# --- ATO 1: A DESCOBERTA E A ESCAVAÇÃO ---
def ato_1_escavacao():
    global sanidade
    cena("ATO 1: O VENTO NA ESCURIDÃO (23 de Março de 2001)")
    print("Você é Ted. Você e seu amigo B exploram a 'Caverna do Mistério',")
    print("um sistema pouco mapeado. No fundo da última câmara conhecida,")
    print("vocês notam uma fenda do tamanho de um punho na parede de calcário.")
    print("De dentro dela sopra uma corrente de ar forte, gelada e constante,")
    print("mesmo não existindo nenhuma outra saída conhecida naquela montanha.")
    print("\nVocês trazem marretas, talhadeiras e uma furadeira a bateria.")
    print("Durante semanas, vocês passam os fins de semana quebrando rocha,")
    print("ensurdecidos pelo barulho no espaço apertado.\n")

    escolha = escolher({
        "1": "Testar o vento com a fumaça de um isqueiro antes de abrir mais.",
        "2": "Focar apenas em quebrar a pedra o mais rápido possível."
    })

    if escolha == "1":
        print("\nVocê acende o isqueiro perto da fenda. A chama não apenas treme:")
        print("o vento sopra com pressão de ventilador, mas por um segundo")
        print("a corrente se inverte e SUGA a fumaça para dentro do abismo,")
        print("como se a caverna estivesse respirando.")
        sanidade -= 10
    else:
        print("\nVocês trabalham até as mãos sangrarem e as baterias acabarem.")
        print("A cada pedaço de rocha removido, o vento gelado fica mais forte")
        print("e traz um cheiro estranho de terra antiga e ozônio.")

    ato_2_tumba_floyd()

# --- ATO 2: A TUMBA DE FLOYD ---
def ato_2_tumba_floyd():
    cena("ATO 2: A TUMBA DE FLOYD (14 de Abril de 2001)")
    print("Após alargar o buraco por quase um mês, a passagem finalmente")
    print("comporta o corpo de um homem. Vocês a batizam de 'Tumba de Floyd',")
    print("em homenagem a Floyd Collins, o explorador que morreu preso em")
    print("uma fenda idêntica em 1925.")
    print("\nO túnel tem cerca de 15 metros de comprimento. Para passar,")
    print("você precisa tirar o capacete, esvaziar os pulmões e se arrastar")
    print("com um braço esticado à frente e outro colado ao corpo.")
    print("\nHoje você vai atravessar primeiro. O que decide levar?\n")

    escolha = escolher({
        "1": "Câmera fotográfica com flash e um pequeno gravador de áudio.",
        "2": "Apenas a câmera fotográfica (menos volume no aperto).",
        "3": "Nenhuma parafernália, apenas a lanterna de mão."
    })

    if escolha == "1":
        inventario["camera"] = True
        inventario["gravador"] = True
        print("\nVocê prende a câmera e o gravador no cinto e entra de bruços.")
    elif escolha == "2":
        inventario["camera"] = True
        print("\nVocê prende apenas a câmera ao corpo e começa a rastejar.")
    else:
        print("\nVocê vai o mais leve possível, empurrando a lanterna à frente.")

    print("A pedra esmaga suas costelas. No meio do túnel, seu peito trava")
    print("por alguns segundos de puro pânico claustrofóbico até você soltar")
    print("todo o ar e conseguir deslizar para o outro lado.")
    ato_3_salao_hieroglifo()

# --- ATO 3: O SALÃO DO HIERÓGLIFO E A ROCHA REDONDA ---
def ato_3_salao_hieroglifo():
    global sanidade
    cena("ATO 3: O SALÃO DO HIERÓGLIFO (21 de Abril de 2001)")
    print("Você emerge em uma câmara ampla e intocada, onde nenhum ser humano")
    print("jamais pisou. B fica vigiando a saída da Tumba de Floyd.")
    print("Ao iluminar as paredes, você encontra duas coisas impossíveis:")
    print("1. Um símbolo estranho — um hieróglifo — riscado na rocha lisa.")
    print("2. Uma gigantesca rocha redonda, quase esférica, bloqueando")
    print("   perfeitamente a continuação do túnel.")
    print("\nDe repente, um som grave e metálico — como uma engrenagem gigante")
    print("ou pedra pesada arrastando — ecoa de trás da rocha redonda.\n")

    escolha = escolher({
        "1": "Encostar o ouvido na rocha e registrar o que puder.",
        "2": "Fotografar o hieróglifo rapidamente e recuar para falar com B."
    })

    if escolha == "1":
        sanidade -= 15
        print("\nVocê encosta o ouvido na pedra gelada. O vento para de soprar.")
        print("De repente, um grito agudo e agonizante irrompe do outro lado,")
        print("seguido por uma pancada seca que faz a rocha vibrar sob sua mão.")
        if inventario["gravador"]:
            print("Você aperta o REC do gravador e captura 10 segundos daquele som!")
        if inventario["camera"]:
            print("Você dispara o flash contra a fresta superior da rocha antes")
            print("de rastejar em desespero de volta pela Tumba de Floyd.")
    else:
        print("\nVocê não arrisca chegar perto da pedra. Tira algumas fotos")
        print("rápidas do hieróglifo e volta rastejando até onde B espera.")

    ato_4_acampamento()

# --- ATO 4: O ACAMPAMENTO SUBTERRÂNEO ---
def ato_4_acampamento():
    global sanidade
    cena("ATO 4: A NOITE DENTRO DA CAVERNA (28 de Abril de 2001)")
    print("Obcecados em descobrir a origem do vento, você e B decidem acampar")
    print("dentro da caverna, montando os sacos de dormir a poucos metros da")
    print("entrada da Tumba de Floyd.")
    print("\nÀs 3 da manhã, no breu absoluto, você acorda sobressaltado.")
    print("B está dormindo pesado ao seu lado, mas há um som claro de algo")
    print("se arrastando por dentro do túnel apertado, vindo na direção de vocês.\n")

    escolha = escolher({
        "1": "Acender a lanterna imediatamente e apontar para a boca da fenda.",
        "2": "Ficar imóvel no escuro e acordar B em silêncio."
    })

    if escolha == "1":
        sanidade -= 15
        print("\nO feixe de luz corta a escuridão e ilumina a entrada do túnel.")
        print("O som de raspagem para instantaneamente. Por uma fração de")
        print("segundo, você vê o reflexo pálido de algo recuando para o fundo")
        print("da fenda, rápido demais para ser humano.")
    else:
        sanidade -= 10
        print("\nVocê tapa a boca de B para ele não fazer barulho. Vocês dois")
        print("ouvem uma respiração pesada na boca do túnel por quase um minuto,")
        print("até o som recuar lentamente para as profundezas da rocha.")

    print("\nVocês juntam os equipamentos no escuro e fogem para a superfície.")
    ato_5_expedicao_joe()

# --- ATO 5: A EXPEDIÇÃO COM JOE ---
def ato_5_expedicao_joe():
    global sanidade
    cena("ATO 5: A EXPEDIÇÃO COM JOE (12 de Maio de 2001)")
    print("B está abalado demais para entrar na fenda novamente. Vocês chamam")
    print("Joe, um amigo escalador cético, experiente e difícil de assustar.")
    print("Joe amarra uma corda de segurança na cintura e rasteja pela Tumba")
    print("de Floyd sozinho, enquanto você e B seguram a outra ponta.")
    print("\nCinco minutos de silêncio se passam. De repente, Joe solta um")
    print("grito abafado de terror puro. A corda estica com uma força absurda,")
    print("como se algo estivesse puxando Joe para o fundo!\n")

    escolha = escolher({
        "1": "Puxar a corda com toda a força junto com B para resgatar Joe.",
        "2": "Soltar a corda para ela não quebrar e gritar por Joe no túnel."
    })

    if escolha == "1":
        print("\nVocês fincam os pés na pedra e puxam até os braços queimarem.")
        print("Joe sai da fenda arranhado, pálido e tremendo incontrolavelmente.")
    else:
        sanidade -= 15
        print("\nA corda desliza queimando suas mãos e desaparece na fenda.")
        print("Segundos depois, Joe emerge sozinho, em estado de choque total,")
        print("com a roupa rasgada e os olhos arregalados.")

    print("\nJoe não diz uma palavra no caminho de volta. No carro, ele apenas")
    print("sussurra: 'A rocha redonda mudou de lugar. Aquilo está lá dentro")
    print("esperando vocês voltarem.' Joe nunca mais atende suas ligações.")
    ato_6_desfecho()

# --- ATO 6: 19 DE MAIO DE 2001 ---
def ato_6_desfecho():
    cena("ATO 6: A ÚLTIMA ATUALIZAÇÃO (19 de Maio de 2001)")
    print("Uma semana após o colapso de Joe, você não consegue mais diferenciar")
    print("o sono da vigília. O hieróglifo da câmara está queimado na sua mente")
    print("como uma cicatriz. B se recusa a pronunciar o nome da caverna.")
    print("Você sabe que o vento gelado não era ar atmosférico — era o hálito")
    print("de algo anterior à própria formação das montanhas.")
    print("\nVocê publica a última entrada no 'Ted's Caving Page':")
    print("'Estou descendo sozinho esta noite. Levo uma pistola, embora")
    print("no fundo eu saiba que chumbo não significa nada para o que está lá.'\n")

    escolha = escolher({
        "1": "Atravessar a Tumba de Floyd e encarar a passagem aberta.",
        "2": "Atravessar a Tumba de Floyd e estudar o hieróglifo antes de entrar."
    })

    inventario["pistola"] = True
    if escolha == "1":
        final_abismo_cosmico(estudou_simbolo=False)
    else:
        final_abismo_cosmico(estudou_simbolo=True)

def final_abismo_cosmico(estudou_simbolo):
    cena("EPÍLOGO: ALÉM DO SALÃO DO HIERÓGLIFO")
    print("Você rasteja pela Tumba de Floyd pela última vez. A rocha parece")
    print("pulsar suavemente, como a garganta de um organismo adormecido.")
    print("Ao emergir no Salão do Hieróglifo, você vê que a gigantesca rocha")
    print("redonda foi rolada para o lado, revelando uma escadaria espiral")
    print("esculpida em ângulos impossíveis que desafiam a geometria humana.")
    time.sleep(1.5)

    if estudou_simbolo:
        print("\nVocê ilumina o hieróglifo na parede. Ao olhar para ele por")
        print("tempo demais, os traços parecem se mover, revelando um mapa")
        print("estelar de constelações que não pertencem a este céu.")
        print("Sua mente começa a ceder diante da idade incomensurável daquele lugar.")
        time.sleep(1.5)

    print("\nVocê desce os degraus impossíveis com a pistola em punho.\n")

    escolha = escolher({
        "1": "Descer até a fonte do vento e do zumbido grave (Final Canônico).",
        "2": "Disparar contra a escuridão quando algo colossal se mover."
    })

    if escolha == "1":
        print("\n" + "=" * 65)
        print("[FINAL 1 — A ARQUITETURA DO INOMINÁVEL]")
        print("=" * 65)
        time.sleep(1)
        print("Os degraus terminam em um abismo subterrâneo sem teto, onde um")
        print("oceano negro e imóvel reflete uma luminescência doentia, sem sol")
        print("nem estrelas. No centro das águas ergue-se um monólito ciclópico,")
        print("coberto pelos mesmos hieróglifos, vibrando com aquele som grave.")
        time.sleep(1.5)
        print("Você deixa a pistola cair. Diante daquela vastidão antiga e")
        print("indiferente à existência humana, o medo dá lugar a uma loucura")
        print("silenciosa. Atrás de você, a rocha redonda rola e sela o mundo.")
        time.sleep(1.5)
        print("\nO site 'Ted's Caving Page' jamais recebeu a atualização prometida")
        print("para 20 de maio de 2001. Ted nunca mais voltou à superfície.")
    else:
        print("\n" + "=" * 65)
        print("[FINAL 2 — O DESPERTAR SOB A TERRA]")
        print("=" * 65)
        time.sleep(1)
        print("O estampido do tiro ecoa por quilômetros nas entranhas da terra,")
        print("como um insulto minúsculo. O zumbido grave para instantaneamente.")
        time.sleep(1.5)
        print("Sua lanterna ilumina uma massa amorfa e colossal de pedra viva,")
        print("membranas pálidas e incontáveis olhos sem pálpebras se abrindo")
        print("nas paredes da própria caverna. Você percebe tarde demais que")
        print("a Caverna do Mistério nunca foi uma formação geológica.")
        time.sleep(1.5)
        print("Sua mente se estilhaça antes mesmo que o ar seja sugado para")
        print("dentro da escuridão. A Tumba de Floyd se fecha como uma mandíbula.")

# Inicia o livro-jogo
ato_1_escavacao()
input("\nPressione ENTER para encerrar o diário de Ted...")


