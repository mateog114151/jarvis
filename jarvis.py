import os
import json
import time
import threading
import requests
import datetime
import random
import pytz
import ollama
import speech_recognition as sr
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

class JarvisOverlord:
    def __init__(self):
        self.is_speaking = False
        self.archivo_db = "jarvis_brain.json"
        self.datos = self._cargar_db()
        self.colombia_tz = pytz.timezone('America/Bogota')

    def _cargar_db(self):
        try:
            with open(self.archivo_db, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {"usuario": {"nombre": "Mateo"}}

    def speak(self, text):
        def _run():
            self.is_speaking = True
            # Limpieza para que Carlos no pronuncie símbolos raros
            clean = text.replace("*", "").replace("`", "").replace("#", "").replace("-", " ")
            print(f"Jarvis: {clean}")
            # -r 175 ajusta la velocidad para que suene más humano
            os.system(f'say -v Carlos -r 175 "{clean}"')
            self.is_speaking = False
        threading.Thread(target=_run).start()

    def respuesta_natural(self, tipo):
        opciones = {
            "exito": ["Hecho.", "Listo, ya quedó anotado.", "Entendido, ya lo registré.", "Sin problema, ya está en la agenda."],
            "error": ["Hubo un pequeño fallo, señor.", "No logré conectar con el servicio ahora mismo.", "Parece que algo salió mal."],
            "espera": ["Un momento...", "Consultando...", "Deme un segundo...", "Revisando su nube..."]
        }
        resp = random.choice(opciones.get(tipo, ["Ok"]))
        if random.random() < 0.2: # Solo dice "Mateo" el 20% de las veces
            resp = f"{resp}, Mateo"
        return resp

    def _get_service(self):
        SCOPES = ['https://www.googleapis.com/auth/calendar']
        creds = None
        if os.path.exists('token.json'):
            creds = Credentials.from_authorized_user_file('token.json', SCOPES)
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
                creds = flow.run_local_server(port=0)
            with open('token.json', 'w') as token:
                token.write(creds.to_json())
        return build('calendar', 'v3', credentials=creds)

    def gestionar_evento(self, data):
        try:
            service = self._get_service()
            accion = data.get("accion")
            titulo = data.get("titulo", "")
            
            if accion == "crear":
                inicio = data.get("fecha", (datetime.datetime.now(self.colombia_tz) + datetime.timedelta(hours=1)).isoformat())
                evento = {
                    'summary': titulo,
                    'start': {'dateTime': inicio, 'timeZone': 'America/Bogota'},
                    'end': {'dateTime': inicio, 'timeZone': 'America/Bogota'},
                }
                service.events().insert(calendarId='primary', body=evento).execute()
                return True

            elif accion in ["eliminar", "actualizar", "consultar"]:
                # Buscar evento por nombre
                busqueda = service.events().list(calendarId='primary', q=titulo).execute()
                eventos = busqueda.get('items', [])
                
                if accion == "consultar":
                    if not eventos: return "No encontré nada parecido en su agenda."
                    t = eventos[0]['start'].get('dateTime', eventos[0]['start'].get('date'))
                    return f"Encontré: {eventos[0]['summary']}, para el {t.split('T')[0]}."

                if not eventos: return False
                
                if accion == "eliminar":
                    service.events().delete(calendarId='primary', eventId=eventos[0]['id']).execute()
                elif accion == "actualizar":
                    ev = eventos[0]
                    ev['summary'] = data.get("nuevo_titulo", titulo)
                    service.events().update(calendarId='primary', eventId=ev['id'], body=ev).execute()
                return True
        except:
            return False

def iniciar():
    jarvis = JarvisOverlord()
    jarvis.speak("Sistemas en línea. ¿En qué puedo ayudarte?")
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        while True:
            if jarvis.is_speaking: continue
            try:
                audio = r.listen(source, timeout=None, phrase_time_limit=5)
                text = r.recognize_google(audio, language='es-CO').lower()
                print(f"Mateo: {text}")

                if "jarvis" in text:
                    query = text.split("jarvis")[-1].strip()
                    ahora = datetime.datetime.now(jarvis.colombia_tz)
                    
                    # CEREBRO: Llama 3 decide qué hacer
                    brain_prompt = f"""
                    Eres Jarvis, un asistente inteligente. Hoy es {ahora.strftime('%Y-%m-%d %H:%M')}.
                    Si el usuario quiere agendar, borrar, actualizar o buscar eventos, responde UNICAMENTE con un JSON.
                    JSON: {{"accion": "crear"|"eliminar"|"actualizar"|"consultar", "titulo": "str", "fecha": "ISO_DATETIME", "nuevo_titulo": "str"}}
                    Si es una charla o pregunta de conocimiento, responde normal y natural.
                    Usuario dice: "{query}"
                    """
                    
                    response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': brain_prompt}])
                    content = response['message']['content'].strip()

                    if "{" in content and "}" in content:
                        try:
                            # Extraer JSON y ejecutar CRUD
                            json_data = json.loads(content[content.find('{'):content.rfind('}')+1])
                            jarvis.speak(jarvis.respuesta_natural("espera"))
                            resultado = jarvis.gestionar_evento(json_data)
                            
                            if isinstance(resultado, str): # Es una consulta
                                jarvis.speak(resultado)
                            elif resultado:
                                jarvis.speak(jarvis.respuesta_natural("exito"))
                            else:
                                jarvis.speak(jarvis.respuesta_natural("error"))
                        except:
                            jarvis.speak("Hubo un error procesando la solicitud lógica.")
                    else:
                        # Respuesta conversacional de Llama 3
                        jarvis.speak(content)

            except:
                continue

if __name__ == "__main__":
    iniciar()
