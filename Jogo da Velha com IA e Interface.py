import tkinter as tk
from tkinter import messagebox
from time import sleep
from random import choice

class JogoDaVelha:
    def __init__(self, root):
        self.root = root
        self.root.title("Jogo da Velha - Humano vs IA")
        self.quadro = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        self.botoes = []
        self.criar_interface()

    def criar_interface(self):
        # Cria a grade de botões 3x3
        for i in range(3):
            linha_botoes = []
            for j in range(3):
                btn = tk.Button(self.root, text="", font=('Arial', 24), width=5, height=2,
                                command=lambda r=i, c=j: self.clique_jogador(r, c))
                btn.grid(row=i, column=j)
                linha_botoes.append(btn)
            self.botoes.append(linha_botoes)

    def clique_jogador(self, r, c):
        # Verifica se a posição está livre
        if self.quadro[r][c] not in ['X', 'O']:
            self.quadro[r][c] = 'X'
            self.botoes[r][c].config(text='X', state='disabled', disabledforeground="blue")
            
            if self.verificar_fim_de_jogo("Você venceu!"):
                return

            # Vez da IA
            self.root.after(500, self.jogada_ia) # Pequeno delay para parecer que a IA pensa

    def jogada_ia(self):
        # Tenta defesa primeiro, depois ataque/aleatório (conforme sua lógica)
        if not self.processar_IA_defesa():
            self.processar_IA_ataque()
        
        self.atualizar_interface()
        self.verificar_fim_de_jogo("Você perdeu OTÁRIO AHAhahAhAH!")

    def atualizar_interface(self):
        for i in range(3):
            for j in range(3):
                if self.quadro[i][j] == 'O':
                    self.botoes[i][j].config(text='O', state='disabled', disabledforeground="red")

    def pode_jogar(self, r, c):
        return self.quadro[r][c] not in ['X', 'O']

    # --- Lógica de IA adaptada do seu código ---
    def processar_IA_defesa(self):
        # Defesa de Linhas, Colunas e Diagonais
        for i in range(3):
            # Linhas
            if self.contar_na_linha(i, 'X') == 2:
                for j in range(3):
                    if self.pode_jogar(i, j):
                        self.quadro[i][j] = 'O'
                        return True
            # Colunas
            if self.contar_na_coluna(i, 'X') == 2:
                for j in range(3):
                    if self.pode_jogar(j, i):
                        self.quadro[j][i] = 'O'
                        return True
        return False

    def processar_IA_ataque(self):
        # Se o centro estiver livre, joga lá (sua lógica original)
        if self.pode_jogar(1, 1):
            self.quadro[1][1] = 'O'
        else:
            # Caso contrário, escolhe aleatório entre os disponíveis
            opcoes = [(r, c) for r in range(3) for c in range(3) if self.pode_jogar(r, c)]
            if opcoes:
                r, c = choice(opcoes)
                self.quadro[r][c] = 'O'

    def contar_na_linha(self, r, simbolo):
        return self.quadro[r].count(simbolo)

    def contar_na_coluna(self, c, simbolo):
        return [self.quadro[0][c], self.quadro[1][c], self.quadro[2][c]].count(simbolo)

    def verificar_fim_de_jogo(self, mensagem_vitoria):
        if self.validar_vitoria():
            messagebox.showinfo("Fim de Jogo", mensagem_vitoria)
            self.root.destroy()
            return True
        if self.validar_velha():
            messagebox.showinfo("Fim de Jogo", "Jogo deu Velha!")
            self.root.destroy()
            return True
        return False

    def validar_vitoria(self):
        # Linhas e Colunas
        for i in range(3):
            if self.quadro[i][0] == self.quadro[i][1] == self.quadro[i][2]: return True
            if self.quadro[0][i] == self.quadro[1][i] == self.quadro[2][i]: return True
        # Diagonais
        if self.quadro[0][0] == self.quadro[1][1] == self.quadro[2][2]: return True
        if self.quadro[0][2] == self.quadro[1][1] == self.quadro[2][0]: return True
        return False

    def validar_velha(self):
        for linha in self.quadro:
            for item in linha:
                if item not in ['X', 'O']: return False
        return True

if __name__ == "__main__":
    root = tk.Tk()
    app = JogoDaVelha(root)
    root.mainloop()
