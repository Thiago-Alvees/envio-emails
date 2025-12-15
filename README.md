# 📧 Envio Automático de E-mails com Anexos

Este projeto tem como objetivo **automatizar o envio de e-mails com anexos personalizados** utilizando Python.  
O script lê uma planilha de contatos, busca os arquivos correspondentes em uma pasta e envia os e-mails com os anexos de forma automática.

---

## 🚀 Funcionalidades
- Leitura de uma planilha Excel (`planilha_contatos.xlsx`) com nomes e e-mails.
- Remoção automática de acentos e caracteres especiais para localizar arquivos PDF.
- Envio de e-mails personalizados com corpo de mensagem e anexos.
- Suporte a servidores SMTP com **TLS (porta 587)** ou **SSL (porta 465)**.
- Tratamento de erros e mensagens de log no console.

---

## 📂 Estrutura de Arquivos

``` 
📁 projeto/ ├── script.py ├── planilha_contatos.xlsx ├── 📁 anexos/ │    ├── Nome1.pdf │    ├── Nome2.pdf │    └── ... └── README.md
```

---

## ⚙️ Configuração

Antes de rodar o script, edite as variáveis de configuração:

```python
SMTP_SERVER = "seu_servidor_smtp.com.br"
SMTP_PORT = 587  # 465 para SSL ou 587 para TLS
EMAIL_REMETENTE = "seu_email@dominio.com.br"
SENHA_EMAIL = "sua_senha"
ASSUNTO_EMAIL = "Assunto do e-mail"
CAMINHO_ANEXOS = "anexos"
```
O corpo do e-mail pode ser personalizado em:
```
CORPO_EMAIL = """Olá {nome},

Segue em anexo o contracheque referente ao mês de setembro.

Atenciosamente,
Teste
"""
```
📊 Planilha de Contatos
A planilha planilha_contatos.xlsx deve conter pelo menos as colunas:
|  |  | 
|  |  | 
|  |  | 



▶️ Como Executar
- Instale as dependências:

```
pip install pandas
```

- Coloque os arquivos PDF correspondentes na pasta anexos/.
- O nome do arquivo deve ser o nome do contato sem acentos (ex: Joao Silva.pdf).
- Execute o script:

```
python script.py
```

- Verifique o console para mensagens de sucesso ou erro.

⚠️ Observações Importantes
- Certifique-se de que o servidor SMTP permite envio de e-mails via script.
- Alguns provedores exigem senhas de aplicativo ou autenticação em dois fatores.
- Os arquivos anexados devem estar nomeados corretamente para serem encontrados.
