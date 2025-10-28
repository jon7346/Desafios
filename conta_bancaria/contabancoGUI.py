# --- ARQUIVO: app_banco_pyside6.py ---

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QLineEdit, QPushButton, QFrame
)
from PySide6.QtGui import QFont # Para estilizar a fonte
from PySide6.QtCore import Qt  # Para alinhamento

# Importa nossa lógica de negócios
from Desafios.conta_bancaria.logica_banco import ContaBancaria

class AppBanco(QWidget):
    """
    Esta classe é a nossa janela principal.
    Ela herda de QWidget (um container básico do PySide6).
    """
    def __init__(self, conta):
        super().__init__() # Inicializa a classe pai (QWidget)
        
        # 1. Armazena o "backend" (o objeto da conta)
        self.conta = conta
        
        # 2. Configura a janela
        self.setWindowTitle("Caixa Eletrônico PySide6")
        self.setGeometry(300, 300, 400, 250) # (x, y, largura, altura)

        # 3. Inicializa a interface do usuário
        self.initUI()

    def initUI(self):
        """Cria e organiza todos os widgets na janela."""
        
        # --- Criando os Widgets (Os "componentes") ---
        
        self.label_titulo = QLabel('Aplicativo do Banco Digital') # criando um label  
        self.label_titulo.setFont(QFont('Helvetica', 16)) 
        self.label_titulo.setAlignment(Qt.AlignCenter)

        self.label_info = QLabel(f"Titular: {self.conta.getNomeTitular()}  |  Conta: {self.conta.getNumeroConta()}")
        self.label_info.setAlignment(Qt.AlignCenter)

        # Este label vai ser atualizado, então guardamos ele com 'self'
        self.label_saldo = QLabel(f"Saldo Atual: R${self.conta.getSaldo():.2f}")
        self.label_saldo.setFont(QFont('Helvetica', 14))
        self.label_saldo.setAlignment(Qt.AlignCenter)

        # Linha divisória
        linha = QFrame()
        linha.setFrameShape(QFrame.HLine) # Horizontal Line
        linha.setFrameShadow(QFrame.Sunken)

        # Campo de entrada (Input)
        self.label_valor = QLabel('Valor:')
        self.input_valor = QLineEdit()
        self.input_valor.setPlaceholderText("Digite o valor")

        # Botões
        self.btn_depositar = QPushButton('Depositar')
        self.btn_sacar = QPushButton('Sacar')

        # Label de Mensagens de status/erro
        self.label_mensagem = QLabel('')
        self.label_mensagem.setAlignment(Qt.AlignCenter)

        # --- Organizando os Layouts ---
        
        # Layout Principal (Vertical)
        layout_principal = QVBoxLayout()
        self.setLayout(layout_principal) # Aplica o layout à janela

        # Layout para a entrada de valor (Horizontal)
        layout_input = QHBoxLayout()
        layout_input.addWidget(self.label_valor)
        layout_input.addWidget(self.input_valor)

        # Layout para os botões (Horizontal)
        layout_botoes = QHBoxLayout()
        layout_botoes.addWidget(self.btn_depositar)
        layout_botoes.addWidget(self.btn_sacar)

        # --- Adicionando widgets ao layout principal ---
        layout_principal.addWidget(self.label_titulo)
        layout_principal.addWidget(self.label_info)
        layout_principal.addWidget(self.label_saldo)
        layout_principal.addWidget(linha)
        layout_principal.addLayout(layout_input)
        layout_principal.addLayout(layout_botoes)
        layout_principal.addWidget(self.label_mensagem)

        # --- Conectando Sinais e Slots ---
        # A parte mais importante do Qt: conectar ações (sinais) a métodos (slots)
        self.btn_depositar.clicked.connect(self.realizar_deposito)
        self.btn_sacar.clicked.connect(self.realizar_saque)

    # --- Slots (Os métodos que são chamados pelos sinais) ---

    def realizar_deposito(self):
        """Slot executado quando o botão 'Depositar' é clicado."""
        try:
            valor = float(self.input_valor.text())
            # Chama o método da nossa CLASSE de lógica
            mensagem = self.conta.depositar(valor)
            self.atualizar_interface(mensagem)
        except ValueError:
            self.atualizar_interface("Erro: Digite um valor numérico válido.")

    def realizar_saque(self):
        """Slot executado quando o botão 'Sacar' é clicado."""
        try:
            valor = float(self.input_valor.text())
            # Chama o método da nossa CLASSE de lógica
            mensagem = self.conta.sacar(valor)
            self.atualizar_interface(mensagem)
        except ValueError:
            self.atualizar_interface("Erro: Digite um valor numérico válido.")
            
    def atualizar_interface(self, mensagem):
        """Método central para atualizar a GUI após uma ação."""
        # Atualiza o saldo na tela
        self.label_saldo.setText(f"Saldo Atual: R${self.conta.getSaldo():.2f}")
        
        # Atualiza a mensagem de status
        self.label_mensagem.setText(mensagem)
        
        # Define a cor da mensagem (vermelho para erro, verde para sucesso)
        if mensagem.startswith("Erro:"):
            self.label_mensagem.setStyleSheet("color: red;")
        else:
            self.label_mensagem.setStyleSheet("color: green;")
            
        # Limpa o campo de entrada
        self.input_valor.clear()


# --- O "Lançador" do App ---
# Este bloco só é executado se o arquivo for rodado diretamente
if __name__ == "__main__":
    # 1. Cria a instância da lógica
    conta_principal = ContaBancaria("001-A", "Ana Silva", 1000.0)
    
    # 2. Cria a aplicação Qt
    app = QApplication(sys.argv)
    
    # 3. Cria a nossa janela e passa a conta para ela
    janela = AppBanco(conta_principal)
    
    # 4. Exibe a janela
    janela.show()
    
    # 5. Inicia o loop de eventos da aplicação
    sys.exit(app.exec())