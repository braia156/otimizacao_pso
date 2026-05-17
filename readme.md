# Laboratório de PSO — Função de Rastrigin

Este repositório contém a implementação do algoritmo de Otimização por Enxame de Partículas (PSO) aplicado à Função de Rastrigin, com o objetivo de analisar o impacto dos coeficientes cognitivo (C1) e social (c2) na convergência do sistema.

---

## O Cenário do Experimento

A função de Rastrigin é um problema clássico de otimização matemática com um domínio de duas variáveis (n=2) no intervalo de [-5.12, 5.12]. O grande desafio dessa função é que ela possui uma quantidade enorme de mínimos locais (armadilhas), mas o seu **mínimo global absoluto está na coordenada (0, 0), onde o resultado da função é exatamente 0**. 

O objetivo do PSO é fazer com que uma nuvem de 30 partículas colabore entre si para encontrar esse ponto zero em até 100 iterações[cite: 5, 621, 622].

---

## Como Interpretar os Gráficos

O script de varredura roda cada configuração de parâmetros várias vezes para tirar uma média justa. Como estamos lidando com um problema de **minimização**, a regra de ouro para ler o gráfico de barras é: **quanto menor a barra (mais perto de zero), melhor foi o desempenho daquela configuração**.

O resultado de cada teste reflete diretamente como o equilíbrio dos coeficientes afeta o comportamento do enxame:

* **Equilíbrio entre c1 e c2:** Quando os valores são balanceados e moderados, o algoritmo atinge o melhor desempenho. As partículas conseguem explorar o mapa sem ficar presas em armadilhas locais e convergem rapidamente para o objetivo.
* **Predomínio de c1 (Cognitivo):** Se as partículas focam demais na própria memória e ignoram o grupo, o algoritmo perde o sentido de enxame. O sistema vira apenas uma série de buscas individuais isoladas, atrasando ou impedindo a convergência.
* **Predomínio de c2 (Social):** Se as partículas apenas seguem o líder e ignoram a própria experiência, a nuvem sofre de convergência prematura. Todo mundo corre para o primeiro ponto razoável encontrado, fazendo o enxame ficar preso em um mínimo local ruim.
* **Valores Extremamente Altos:** Coeficientes muito elevados geram passos longos e agressivos demais. Mesmo com travas de segurança, as partículas ganham tanta velocidade que ficam orbitando ou passando direto pelo ponto ideal, prejudicando a precisão final.