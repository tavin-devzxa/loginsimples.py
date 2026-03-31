import customtkinter as ctk
import webbrowser

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')

usuario_crt = 'otavio'
senha_crt = 'otavio123'
idade_crt = 18

#criação app

app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('500x720')
app.minsize(350, 420)

#funções

def pegar_dados():
    return (
        campo_usuario.get(),
        campo_senha.get(),
        campo_idade.get()
    )


def limpar_campos():
    campo_usuario.delete(0, 'end')
    campo_senha.delete(0, 'end')
    campo_idade.delete(0, 'end')
    feed.configure(text='')


def mostrar_senha():
    if campo_senha.get('show') == '*':
        campo_senha.configure(show='')
        botao_mostrar.configure(text='Ocultar senha')
    else:
        campo_senha.configure(show='*')
        botao_mostrar.configure(text='Mostrar senha')


def validar_idade(idade):
    try:
        return int(idade)
    except ValueError:
        return None


def verificar_login():
    usuario, senha, idade = pegar_dados()

    if not usuario or not senha or not idade:
        feed.configure(text='Preencha todos os campos!', text_color='red')
        return

    idade_int = validar_idade(idade)

    if idade_int is None:
        feed.configure(text='Idade inválida! Digite apenas números.', text_color='red')
        return

    if usuario != usuario_crt:
        feed.configure(text='Usuário incorreto', text_color='red')

    elif senha != senha_crt:
        feed.configure(text='Senha incorreta', text_color='red')

    elif idade_int < idade_crt:
        feed.configure(text='Idade não permitida', text_color='red')

    else:
        feed.configure(text='Login realizado com sucesso!', text_color='green')


def link_secreto():
    usuario, senha, idade = pegar_dados()
    idade_int = validar_idade(idade)

    if (
        usuario == usuario_crt
        and senha == senha_crt
        and idade_int is not None
        and idade_int >= idade_crt
    ):
        webbrowser.open('https://www.youtube.com/watch?v=dQw4w9WgXcQ')
    else:
        feed.configure(text='Acesso negado ao conteúdo secreto', text_color='red')


# interface

# frame literalmente div só q do paitum
frame = ctk.CTkFrame(app, corner_radius=12)
frame.pack(pady=(20, 20), fill='both', expand=True)

# Título
ctk.CTkLabel(frame, text='Sistema de Login', font=('Arial', 20, 'bold')).pack(pady=15)

# Usuário
ctk.CTkLabel(frame, text='Usuário:').pack(pady=(10, 5))
campo_usuario = ctk.CTkEntry(frame, placeholder_text='Digite seu usuário')
campo_usuario.pack(pady=5)

# Idade
ctk.CTkLabel(frame, text='Idade:').pack(pady=(10, 5))
campo_idade = ctk.CTkEntry(frame, placeholder_text='Digite sua idade')
campo_idade.pack(pady=5)

# Senha
ctk.CTkLabel(frame, text='Senha:').pack(pady=(10, 5))
campo_senha = ctk.CTkEntry(frame, placeholder_text='Digite sua senha', show='*')
campo_senha.pack(pady=5)

botao_mostrar = ctk.CTkButton(frame, text='Mostrar senha', command=mostrar_senha)
botao_mostrar.pack(pady=5)

# Botões
ctk.CTkButton(frame, text='Login', command=verificar_login).pack(pady=10)
ctk.CTkButton(frame, text='Limpar campos', command=limpar_campos).pack(pady=5)
ctk.CTkButton(frame, text='Área secreta', command=link_secreto).pack(pady=15)

# Feedback
feed = ctk.CTkLabel(frame, text='')
feed.pack(pady=10)

app.mainloop()
