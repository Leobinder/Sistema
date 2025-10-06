import smtplib
from email.message import EmailMessage
import os
import streamlit as st
import logging

def enviar_email(destinatario, arquivo='relatorio_estoque.xlsx'):
    try:
        msg = EmailMessage()
        msg['Subject'] = 'Relatório de Estoque'
        msg['From'] = os.environ.get('EMAIL_USER')
        msg['To'] = destinatario
        msg.set_content('Segue em anexo o relatório de estoque atualizado.')
        with open(arquivo, 'rb') as f:
            msg.add_attachment(f.read(), maintype='application',
                               subtype='vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                               filename=arquivo)
        with smtplib.SMTP('smtp.dominio.com', 587) as smtp:
            smtp.starttls()
            smtp.login(os.environ.get('EMAIL_USER'), os.environ.get('EMAIL_PASS'))
            smtp.send_message(msg)
        st.success(f"📧 Relatório enviado para {destinatario}")
    except Exception as e:
        st.error(f"Erro ao enviar e-mail: {e}")
        logging.error(f"Erro ao enviar e-mail: {e}")