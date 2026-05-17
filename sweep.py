import numpy as np
import matplotlib.pyplot as plt

# 1. Configurações da Função de Rastrigin (Slide 42)
A = 10
X_MIN, X_MAX = -5.12, 5.12
N_DIM = 2

def rastrigin(x):
    """Calcula a função de Rastrigin para uma matriz de posições"""
    return A * N_DIM + np.sum(x**2 - A * np.cos(2 * np.pi * x), axis=-1)

# Parâmetros do enunciado do laboratório (Slide 42 e 43)
N_PARTICLES = 30
MAX_ITER = 100
PAIRS_TO_TEST = [[0, 1], [1, 0], [1, 1], [1, 0.1], [2, 2], [4, 4]]
RUNS_PER_PAIR = 10  # Quantas vezes rodar cada par para tirar uma média justa

def run_pso(c1, c2):
    """Executa uma única rodada do PSO e retorna o melhor fitness final"""
    # Fator de Constrição dinâmico (Slide 31)
    phi = c1 + c2
    chi = 2 / abs(2 - phi - np.sqrt(phi**2 - 4 * phi)) if phi > 4 else 1.0
    
    # Inércia linear (Slide 22)
    w_max, w_min = 0.9, 0.4
    
    # Inicialização aleatória
    positions = np.random.uniform(X_MIN, X_MAX, (N_PARTICLES, N_DIM))
    velocities = np.random.uniform(-1, 1, (N_PARTICLES, N_DIM))
    
    pbest_positions = np.copy(positions)
    pbest_fitness = rastrigin(positions)
    
    gbest_fitness = np.min(pbest_fitness)
    gbest_position = np.copy(pbest_positions[np.argmin(pbest_fitness)])
    
    # Loop de iterações
    for k in range(MAX_ITER):
        w = w_max - k * ((w_max - w_min) / MAX_ITER)
        
        for i in range(N_PARTICLES):
            r1, r2 = np.random.rand(), np.random.rand()
            
            # Atualização de Velocidade e Posição (Slides 14 e 31)
            velocities[i] = chi * (w * velocities[i] + c1 * r1 * (pbest_positions[i] - positions[i]) + c2 * r2 * (gbest_position - positions[i]))
            positions[i] += velocities[i]
            
            # Restrições de fronteira (Slide 21)
            for j in range(N_DIM):
                if positions[i, j] < X_MIN:
                    positions[i, j] = X_MIN
                    velocities[i, j] = 0
                elif positions[i, j] > X_MAX:
                    positions[i, j] = X_MAX
                    velocities[i, j] = 0
            
            # Avaliação
            current_fit = rastrigin(positions[i])
            if current_fit < pbest_fitness[i]:
                pbest_positions[i] = np.copy(positions[i])
                pbest_fitness[i] = current_fit
                if current_fit < gbest_fitness:
                    gbest_fitness = current_fit
                    gbest_position = np.copy(positions[i])
                    
    return gbest_fitness

# 2. Execução da Varredura de Parâmetros
results = {}

print("Iniciando a varredura de parâmetros...")
for pair in PAIRS_TO_TEST:
    c1, c2 = pair[0], pair[1]
    pair_label = f"c1={c1}, c2={c2}"
    
    # Executa múltiplas vezes para mitigar o efeito estocástico (Slide 40)
    fitness_runs = []
    for _ in range(RUNS_PER_PAIR):
        fit = run_pso(c1, c2)
        fitness_runs.append(fit)
        
    # Calcula a média dos resultados obtidos
    results[pair_label] = np.mean(fitness_runs)
    print(f" Concluído: {pair_label} | Fitness Médio: {results[pair_label]:.4f}")

# 3. Organização e Ordenação dos Dados para o Gráfico
# Como o objetivo é MINIMIZAÇÃO, os menores valores de fitness são os melhores!
sorted_results = sorted(results.items(), key=lambda item: item[1])
labels = [item[0] for item in sorted_results]
values = [item[1] for item in sorted_results]

# 4. Geração do Gráfico de Desempenho
plt.figure(figsize=(10, 6))
bars = plt.bar(labels, values, color='#2ca02c', edgecolor='black', alpha=0.8)

# Customização do Gráfico
plt.title("Comparação de Desempenho do PSO (Função de Rastrigin)\nMédia de 10 Execuções por Configuração", fontsize=12, pad=15)
plt.xlabel("Configurações de Parâmetros (c1 e c2)", fontsize=11, labelpad=10)
plt.ylabel("Mínimo Encontrado", fontsize=11, labelpad=10)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Adiciona os valores numéricos no topo de cada barra para facilitar a leitura
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,
             f'{height:.2f}',
             ha='center', va='bottom', fontsize=10, weight='bold')

plt.tight_layout()

# Salva o gráfico resultante como imagem
plt.savefig("pso_parameter_comparison.png", dpi=300)
print("\nGráfico comparativo salvo com sucesso como 'pso_parameter_comparison.png'!")
plt.show()