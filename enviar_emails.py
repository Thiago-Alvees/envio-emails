import pandas as pd
import smtplib
import os
from email.message import EmailMessage
import unicodedata
import re

# === FUNÇÃO PARA REMOVER ACENTOS ===
def remover_acentos(texto):
    # Normaliza e remove acentos
    texto_normalizado = unicodedata.normalize('NFKD', texto)
    texto_sem_acento = texto_normalizado.encode('ASCII', 'ignore').decode('utf-8')
    # Remove caracteres especiais, se houver
    texto_limpo = re.sub(r'[^\w\s]', '', texto_sem_acento)
    # Remove espaços extras
    texto_limpo = texto_limpo.strip()
    return texto_limpo

# === CONFIGURAÇÕES DO SERVIDOR ===
SMTP_SERVER = "Preencher com o endereço do servidor ex: exemplo.com.br"  # exemplo
SMTP_PORT = 587                         # 465 (SSL) ou 587 (TLS)
EMAIL_REMETENTE = "Preencha com o e-mail do qual deseja disparar as mensagens ex: teste@exemplo.com.br"
SENHA_EMAIL = "Preencha com a senha do e-mail"

# === CONFIGURAÇÕES DO E-MAIL ===
CAMINHO_ANEXOS = "anexos"
ASSUNTO_EMAIL = "Preencher com o assunto do e-mail ex: Envio de Contracheque Setembro"
CORPO_EMAIL = """Olá {nome},

Segue em anexo o contracheque referente ao mês de setembro.

Atenciosamente,
Eulalia
DP/RN Backoffice - Logos
"""

# === 1. Ler planilha ===
df = pd.read_excel("planilha_contatos.xlsx")

# === 2. Enviar e-mails ===
for index, row in df.iterrows():
    nome = row['Nome']
    email_destino = row['Email']

    # Remove acentos do nome para buscar arquivo
    nome_arquivo_sem_acentos = remover_acentos(nome)
    nome_arquivo = f"{nome_arquivo_sem_acentos}.pdf"
    caminho_arquivo = os.path.join(CAMINHO_ANEXOS, nome_arquivo)

    if not os.path.exists(caminho_arquivo):
        print(f"Arquivo não encontrado para {nome}: {caminho_arquivo}")
        continue

    # Criar mensagem
    msg = EmailMessage()
    msg['Subject'] = ASSUNTO_EMAIL
    msg['From'] = EMAIL_REMETENTE
    msg['To'] = email_destino
    msg.set_content(CORPO_EMAIL.format(nome=nome))

    # Anexar arquivo
    with open(caminho_arquivo, 'rb') as f:
        msg.add_attachment(f.read(), maintype='application', subtype='pdf', filename=nome_arquivo)

    # Enviar
    try:
        if SMTP_PORT == 465:
            server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
        else:
            server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
            server.starttls()  # ativa TLS se necessário

        server.login(EMAIL_REMETENTE, SENHA_EMAIL)
        server.send_message(msg)
        server.quit()

        print(f"E-mail enviado para {nome} ({email_destino})")

    except Exception as e:
        print(f"Erro ao enviar para {nome}: {e}")
