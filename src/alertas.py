def avaliar(dados):
    alertas = []
    acoes = []

    if dados["temperatura"] > 70:
        alertas.append(" Possível foco de incêndio detectado.")

    if dados["energia"] < 20:
        alertas.append(" Energia crítica.")
        acoes.append("Ativar modo economia de energia.")

    if dados["buffer"] > 80:
        alertas.append(" Buffer quase cheio.")
        acoes.append("Priorizar transmissão das imagens.")

    if dados["geolocalizacao"] < 90:
        alertas.append(" Precisão de geolocalização reduzida.")

    return alertas, acoes