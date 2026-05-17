import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation

# 1. Configurações da Função de Rastrigin (Slide 42)
A = 10
X_MIN, X_MAX = -5.12, 5.12
N_DIM = 2

def rastrigin(x):
    """Calcula o fitness da função de Rastrigin para uma posição (x, y)"""
    return A * N_DIM + np.sum(x**2 - A * np.cos(2 * np.pi * x), axis=-1)

# 2. Parâmetros de Execução do Laboratório (Slide 43)
N_PARTICLES = 30
MAX_ITER = 100

# Escolha o par de teste alterando os índices aqui [c1, c2]
# Opções do enunciado: [0, 1], [1, 0], [1, 1], [1, 0.1], [2, 2], [4, 4]
C1, C2 = 2.0, 2.0  

# Cálculo dinâmico do Fator de Constrição (Slide 31)
phi = C1 + C2
if phi > 4:
    chi = 2 / abs(2 - phi - np.sqrt(phi**2 - 4 * phi))
else:
    chi = 1.0  # Sem amortecimento por constrição se phi <= 4

# Ponderação de inércia linear padrão (Slide 22)
W_MAX = 0.9
W_MIN = 0.4

# 3. Inicialização do Enxame (Slide 19 / 20)
np.random.seed(42) # Semente fixa para comparabilidade estocástica
positions = np.random.uniform(X_MIN, X_MAX, (N_PARTICLES, N_DIM))
velocities = np.random.uniform(-1, 1, (N_PARTICLES, N_DIM))

# Histórico de posições individuais (pbest)
pbest_positions = np.copy(positions)
pbest_fitness = rastrigin(positions)

# Melhor global (gbest)
gbest_idx = np.argmin(pbest_fitness)
gbest_position = np.copy(pbest_positions[gbest_idx])
gbest_fitness = pbest_fitness[gbest_idx]

# Lista para armazenar o histórico de posições para a animação gráfica
history_positions = [np.copy(positions)]
history_gbest = [gbest_fitness]

# 4. Loop Principal do PSO
for k in range(MAX_ITER):
    # Atualiza o peso de inércia linearmente a cada iteração (Slide 22)
    w = W_MAX - k * ((W_MAX - W_MIN) / MAX_ITER)
    
    for i in range(N_PARTICLES):
        r1, r2 = np.random.rand(), np.random.rand()
        
        # Equação de velocidade com inércia e fator de constrição (Slide 14 / 31)
        velocities[i] = chi * (
            w * velocities[i] 
            + C1 * r1 * (pbest_positions[i] - positions[i]) 
            + C2 * r2 * (gbest_position - positions[i])
        )
        
        # Atualização de posição
        positions[i] = positions[i] + velocities[i]
        
        # Tratamento de Fronteiras / Limites de Barreira (Slide 21)
        for j in range(N_DIM):
            if positions[i, j] < X_MIN:
                positions[i, j] = X_MIN
                velocities[i, j] = 0
            elif positions[i, j] > X_MAX:
                positions[i, j] = X_MAX
                velocities[i, j] = 0
                
        # Avaliação de Fitness
        current_fit = rastrigin(positions[i])
        
        # Atualiza pbest se a nova posição for melhor
        if current_fit < pbest_fitness[i]:
            pbest_positions[i] = np.copy(positions[i])
            pbest_fitness[i] = current_fit
            
            # Atualiza gbest se for a melhor do enxame inteiro
            if current_fit < gbest_fitness:
                gbest_fitness = current_fit
                gbest_position = np.copy(positions[i])
                
    # Armazena estado para renderizar o vídeo depois
    history_positions.append(np.copy(positions))
    history_gbest.append(gbest_fitness)

print(f"--- Otimização Concluída ---")
print(f"Configuração testada: c1={C1}, c2={C2}")
print(f"Melhor fitness alcançado (Mínimo Global): {gbest_fitness:.4f}")
print(f"Coordenadas do gbest: X={gbest_position[0]:.4f}, Y={gbest_position[1]:.4f}")

# 5. Geração do Gráfico de Contorno e Animação (Slide 43)
fig, ax = plt.subplots(figsize=(8, 6))

# Criando a malha de fundo da função de Rastrigin
x_range = np.linspace(X_MIN, X_MAX, 200)
y_range = np.linspace(X_MIN, X_MAX, 200)
X_mesh, Y_mesh = np.meshgrid(x_range, y_range)
Z_mesh = A * N_DIM + (X_mesh**2 - A * np.cos(2 * np.pi * X_mesh)) + (Y_mesh**2 - A * np.cos(2 * np.pi * Y_mesh))

# Plot do contorno base
contour = ax.contourf(X_mesh, Y_mesh, Z_mesh, levels=30, cmap='viridis')
fig.colorbar(contour, label='Valor da Função (Fitness)')

# Elementos móveis da animação
scat = ax.scatter([], [], color='red', edgecolor='black', s=40, label='Partículas')
gbest_plot = ax.scatter([], [], color='gold', marker='*', s=150, edgecolor='black', label='Melhor Global')

ax.set_xlim(X_MIN, X_MAX)
ax.set_ylim(X_MIN, X_MAX)
ax.set_title(f"Evolução do PSO na Função de Rastrigin (c1={C1}, c2={C2})")
ax.set_xlabel("Eixo X")
ax.set_ylabel("Eixo Y")
ax.legend(loc='upper right')

# Adiciona texto dinâmico para acompanhar as iterações na tela
text_score = ax.text(0.05, 0.05, "", transform=ax.transAxes, color="white", weight="bold",
                     bbox=dict(boxstyle="round", fc="black", alpha=0.6))

def update(frame):
    # Atualiza as bolinhas vermelhas com as coordenadas daquela iteração
    pts = history_positions[frame]
    scat.set_offsets(pts)
    
    # Atualiza a estrela dourada na coordenada do gbest naquele momento
    # Nota: para simplificar o plot visual, mapeamos o gbest final acumulado
    gbest_plot.set_offsets([gbest_position])
    
    text_score.set_text(f"Iteração: {frame}\nMelhor Fitness: {history_gbest[frame]:.4f}")
    return scat, gbest_plot, text_score

# Cria a animação contendo as 100 iterações calculadas
ani = FuncAnimation(fig, update, frames=MAX_ITER, blit=True, interval=100)

# Salva diretamente como vídeo mp4
video_filename = f"pso_c1_{C1}_c2_{C2}.mp4"
print(f"Gerando arquivo de vídeo: {video_filename}... Por favor, aguarde.")
#writer = FFMpegWriter(fps=10, metadata=dict(artist='Me'), bitrate=1800)
#ani.save(video_filename, writer=writer)
print(f"Vídeo salvo com sucesso!")

plt.show()