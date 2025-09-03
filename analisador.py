import tkinter as tk
from tkinter import filedialog, ttk, scrolledtext
import time
import random
import sys

# --- Lógica do Analisador (Backend) ---
# Aqui ficam os algoritmos e as funções de análise que serão usadas no programa.

# Algoritmo de ordenação por inserção (O(n^2))
# Percorre o array e insere cada elemento na posição correta, comparando com os anteriores
def ordenacao_por_insercao(arr):
    for i in range(1, len(arr)):
        chave = arr[i]
        j = i - 1
        while j >= 0 and chave < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = chave
    return arr

# Algoritmo Merge Sort (O(n log n))
# Divide o array ao meio recursivamente e depois intercala ordenando
def merge_sort(arr):
    if len(arr) > 1:
        meio = len(arr) // 2
        metade_esquerda = arr[:meio]
        metade_direita = arr[meio:]
        merge_sort(metade_esquerda)
        merge_sort(metade_direita)
        i = j = k = 0
        # Intercala as metades já ordenadas
        while i < len(metade_esquerda) and j < len(metade_direita):
            if metade_esquerda[i] < metade_direita[j]:
                arr[k] = metade_esquerda[i]; i += 1
            else:
                arr[k] = metade_direita[j]; j += 1
            k += 1
        # Copia os elementos restantes
        while i < len(metade_esquerda):
            arr[k] = metade_esquerda[i]; i += 1; k += 1
        while j < len(metade_direita):
            arr[k] = metade_direita[j]; j += 1; k += 1
    return arr

# Algoritmo de Busca Binária (O(log n))
# Busca eficiente em listas ordenadas
def busca_binaria(arr, alvo):
    baixo, alto = 0, len(arr) - 1
    while baixo <= alto:
        meio = (alto + baixo) // 2
        if arr[meio] < alvo: baixo = meio + 1
        elif arr[meio] > alvo: alto = meio - 1
        else: return meio
    return -1

# Função para medir o tempo de execução de um algoritmo
# Roda o algoritmo para diferentes tamanhos de entrada e registra o tempo
def medir_tempo_logic(funcao_algoritmo, nome_algoritmo):
    sys.setrecursionlimit(20000)  # aumenta limite da recursão (necessário pro Merge Sort em listas grandes)
    output = []
    output.append(f"--- Medindo Performance de: {nome_algoritmo} ---\n")
    output.append("Tamanho (N), Tempo (segundos)\n")
    output.append("----------------------------------\n")

    # Defino os tamanhos de entrada (N) a serem testados
    tamanhos_n = [100, 200, 400, 800, 1600, 3200, 6400, 12800]
    if nome_algoritmo == "Ordenação por Inserção O(n^2)":
        tamanhos_n = [100, 200, 400, 800, 1600, 3200]  # Evitar listas muito grandes para inserção

    for n in tamanhos_n:
        dados_teste = [random.randint(0, n) for _ in range(n)]
        
        # Se for busca binária, preciso ordenar os dados antes
        if "Busca Binária" in nome_algoritmo:
            dados_teste.sort()
            alvo = random.randint(0, n)
            algoritmo_a_executar = lambda: funcao_algoritmo(dados_teste, alvo)
        else:
            algoritmo_a_executar = lambda: funcao_algoritmo(dados_teste.copy())

        inicio = time.perf_counter()
        algoritmo_a_executar()
        fim = time.perf_counter()
        tempo_gasto = fim - inicio
        
        output.append(f"{n}, {tempo_gasto:.6f}\n")

        # Se demorar muito, interrompo o teste
        if tempo_gasto > 10.0:
            output.append("Execução demorou mais de 10 segundos. Interrompendo...\n")
            break
            
    return "".join(output)

# Função que faz análise estática de um código Python (.py)
# Conta quantos loops existem e calcula o nível de aninhamento
def analise_estatica_logic(nome_arquivo):
    output = []
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines()
            output.append(f"Arquivo '{nome_arquivo}' aberto com sucesso.\n\n")
            
            loops_encontrados = 0
            nivel_max_aninhamento = 0
            pilha_indentacao = [0]  # Simula pilha de indentação

            for linha in linhas:
                linha_limpa = linha.lstrip()
                if not linha_limpa or linha_limpa.startswith('#'): continue

                indentacao_atual = len(linha) - len(linha_limpa)
                while indentacao_atual < pilha_indentacao[-1]: pilha_indentacao.pop()
                if indentacao_atual > pilha_indentacao[-1]: pilha_indentacao.append(indentacao_atual)

                # Verifico se a linha tem um loop
                if linha_limpa.startswith("for ") or linha_limpa.startswith("while "):
                    loops_encontrados += 1
                    nivel_aninhamento_atual = len(pilha_indentacao)
                    if nivel_aninhamento_atual > nivel_max_aninhamento:
                        nivel_max_aninhamento = nivel_aninhamento_atual
            
            # Relatório final
            output.append("--- Relatório da Análise Estática ---\n")
            output.append(f"Total de laços (for/while) encontrados: {loops_encontrados}\n")
            output.append(f"Nível máximo de aninhamento de laço: {nivel_max_aninhamento}\n")
            output.append("------------------------------------------\n")
            output.append("Estimativa de Complexidade (Pior Caso):\n")
            if loops_encontrados == 0:
                output.append("O(1) - Nenhum laço encontrado.\n")
            elif nivel_max_aninhamento == 1:
                output.append("O(n) - Laços não aninhados.\n")
            else:
                output.append(f"O(n^{nivel_max_aninhamento}) - Baseado no aninhamento máximo.\n")

    except FileNotFoundError:
        return f"Erro: Arquivo '{nome_arquivo}' não encontrado."
    except Exception as e:
        return f"Ocorreu um erro inesperado: {e}"
    
    return "".join(output)

# --- Interface Gráfica (Frontend) ---
# Toda a parte da interface que o usuário vai ver

class AnalisadorGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Analisador de Algoritmos")
        self.geometry("700x550")
        
        # Estilo da interface
        style = ttk.Style(self)
        style.theme_use('clam')

        # Container principal
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill="both", expand=True)

        # --- Seção de Análise Estática ---
        estatica_frame = ttk.LabelFrame(main_frame, text="Análise Estática de Código Fonte (.py)", padding="10")
        estatica_frame.pack(fill="x", expand=True, pady=5)

        self.filepath_label = ttk.Label(estatica_frame, text="Nenhum arquivo selecionado.")
        self.filepath_label.pack(side="left", fill="x", expand=True, padx=5)

        select_btn = ttk.Button(estatica_frame, text="Selecionar Arquivo", command=self.select_file)
        select_btn.pack(side="left", padx=5)

        run_static_btn = ttk.Button(estatica_frame, text="Analisar", command=self.run_static_analysis)
        run_static_btn.pack(side="left", padx=5)
        
        # --- Seção de Análise Empírica ---
        empirica_frame = ttk.LabelFrame(main_frame, text="Análise Empírica (Medição de Tempo)", padding="10")
        empirica_frame.pack(fill="x", expand=True, pady=10)

        # Dicionário de algoritmos disponíveis
        self.algoritmos = {
            "Ordenação por Inserção O(n^2)": ordenacao_por_insercao,
            "Merge Sort O(n log n)": merge_sort,
            "Busca Binária O(log n)": busca_binaria
        }
        
        # Combobox para escolher algoritmo
        self.algo_combobox = ttk.Combobox(empirica_frame, values=list(self.algoritmos.keys()), state="readonly")
        self.algo_combobox.pack(side="left", fill="x", expand=True, padx=5)
        self.algo_combobox.set("Selecione um algoritmo para medir")

        run_empirical_btn = ttk.Button(empirica_frame, text="Medir Performance", command=self.run_empirical_analysis)
        run_empirical_btn.pack(side="left", padx=5)

        # --- Área de Resultados ---
        resultado_frame = ttk.LabelFrame(main_frame, text="Resultados", padding="10")
        resultado_frame.pack(fill="both", expand=True)

        self.result_text = scrolledtext.ScrolledText(resultado_frame, wrap=tk.WORD, width=80, height=20)
        self.result_text.pack(fill="both", expand=True)

        self.selected_file = ""  # Guarda o caminho do arquivo selecionado

    # Função para abrir o seletor de arquivos
    def select_file(self):
        self.selected_file = filedialog.askopenfilename(
            title="Selecione um arquivo Python",
            filetypes=(("Python files", "*.py"), ("All files", "*.*"))
        )
        if self.selected_file:
            # Mostro só o nome do arquivo, sem caminho completo
            filename = self.selected_file.split("/")[-1]
            self.filepath_label.config(text=filename)
        else:
            self.filepath_label.config(text="Nenhum arquivo selecionado.")

    # Executa a análise estática no arquivo selecionado
    def run_static_analysis(self):
        if not self.selected_file:
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert(tk.END, "Por favor, selecione um arquivo primeiro.")
            return

        resultado = analise_estatica_logic(self.selected_file)
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert(tk.END, resultado)

    # Executa a análise empírica (tempo de execução)
    def run_empirical_analysis(self):
        selected_algo_name = self.algo_combobox.get()
        if selected_algo_name not in self.algoritmos:
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert(tk.END, "Por favor, selecione um algoritmo válido.")
            return

        # Mostro aviso para o usuário que vai demorar um pouco
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert(tk.END, "Calculando... Isso pode levar alguns segundos.")
        self.update_idletasks() # Força a atualização da UI

        algo_func = self.algoritmos[selected_algo_name]
        resultado = medir_tempo_logic(algo_func, selected_algo_name)
        
        # Mostro o resultado final
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert(tk.END, resultado)

# Execução principal do programa
if __name__ == "__main__":
    app = AnalisadorGUI()
    app.mainloop()
