import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator
from difflib import SequenceMatcher
import random
import re

# 🎮 VOICE TRANSLATOR CHALLENGE

print("\n===================================")
print("🎤 VOICE TRANSLATOR CHALLENGE 🌎")
print("===================================")

print("\n¡Bienvenido al juego de traducción!")
print("Traduce las frases del español al inglés.")
print("Habla claramente usando tu micrófono.\n")

# 🎚️ NIVELES DE DIFICULTAD

niveles = {
"1": {
"nombre": "Fácil 😊",
"duration": 4,
"vidas": 5,
"preguntas": [
("Hola", "hello"),
("Buenos días", "good morning"),
("Gracias", "thank you"),
("Adiós", "goodbye"),
("Por favor", "please")
]
},

"2": {
"nombre": "Medio 😎",
"duration": 6,
"vidas": 4,
"preguntas": [
("¿Cómo estás?", "how are you"),
("Me gusta la música", "i like music"),
("Tengo un perro", "i have a dog"),
("Buenos días a todos", "good morning everyone"),
("Quiero aprender inglés", "i want to learn english")
]
},

"3": {
"nombre": "Difícil 🔥",
"duration": 8,
"vidas": 3,
"preguntas": [
("Estoy aprendiendo un nuevo idioma",
"i am learning a new language"),

("Me gustaría viajar por el mundo",
"i would like to travel around the world"),

("La tecnología facilita nuestra vida",
"technology makes our life easier"),

("Debemos cuidar el medio ambiente",
"we must take care of the environment"),

("La inteligencia artificial es interesante",
"artificial intelligence is interesting")
]
}
}

# ELEGIR DIFICULTAD

print("Selecciona tu dificultad:")
print("1. Fácil 😊")
print("2. Medio 😎")
print("3. Difícil 🔥")

opcion = input("\nEscribe 1, 2 o 3: ")

while opcion not in niveles:
	opcion = input("Opción incorrecta. Elige 1, 2 o 3: ")

nivel = niveles[opcion]

duration = nivel["duration"]
vidas = nivel["vidas"]
puntos = 0

preguntas = nivel["preguntas"].copy()
random.shuffle(preguntas)

# 🎤 CONFIGURACIÓN DEL MICRÓFONO

sample_rate = 44100
recognizer = sr.Recognizer()

# FUNCIÓN PARA LIMPIAR TEXTO

def limpiar_texto(texto):
	texto = texto.lower()
	texto = re.sub(r"[^\w\s]", "", texto)
	return " ".join(texto.split())

# FUNCIÓN PARA GRABAR VOZ

def grabar_audio():
	print("\n🎤 ¡Habla ahora! Tienes", duration, "segundos...")

	recording = sd.rec(
		int(duration * sample_rate),
		samplerate=sample_rate,
		channels=1,
		dtype="int16"
	)

	sd.wait()

	wav.write("output.wav", sample_rate, recording)

	print("✅ Grabación completada.")

# FUNCIÓN PARA RECONOCER VOZ

def reconocer_voz():
	with sr.AudioFile("output.wav") as source:
		audio = recognizer.record(source)

	try:
		texto = recognizer.recognize_google(
			audio,
			language="en-US"
		)

		print("🗣️ Dijiste:", texto)
		return texto

	except sr.UnknownValueError:
		print("❌ No se pudo reconocer tu voz.")
		return None

	except sr.RequestError:
		print("⚠️ Error de conexión con el servicio.")
		return None

# FUNCIÓN PARA TRADUCIR

def traducir(texto):
	try:
		resultado = GoogleTranslator(
			source="en",
			target="es"
		).translate(texto)

		return resultado

	except Exception:
		return "No se pudo realizar la traducción."

# FUNCIÓN PARA EVALUAR RESPUESTAS

def evaluar(respuesta, correcta):

	respuesta = limpiar_texto(respuesta)
	correcta = limpiar_texto(correcta)

	similitud = SequenceMatcher(
		None,
		respuesta,
		correcta
	).ratio()

	if similitud >= 0.90:
		return 10

	elif similitud >= 0.70:
		return 5

	else:
		return 0

# 🏆 INICIO DEL JUEGO

print("\n===================================")
print("🎮 COMIENZA EL DESAFÍO")
print("Dificultad:", nivel["nombre"])
print("❤️ Vidas:", vidas)
print("===================================")

for numero, pregunta in enumerate(preguntas, start=1):

	if vidas <= 0:
		break

	frase_espanol, respuesta_correcta = pregunta

	print("\n-----------------------------------")
	print("📝 Pregunta", numero, "de", len(preguntas))
	print("🌎 Traduce al inglés:")
	print("👉", frase_espanol)
	print("-----------------------------------")

	input("Presiona ENTER para comenzar a grabar...")

	grabar_audio()

	respuesta = reconocer_voz()

	if respuesta is None:
		vidas -= 1
		print("💔 Perdiste una vida.")
		print("❤️ Vidas restantes:", vidas)
		continue

	# TRADUCIR LA RESPUESTA DEL JUGADOR

	traduccion = traducir(respuesta)

	print("\n🌎 Tu traducción al español:", traduccion)

	# EVALUAR RESULTADO

	puntos_ganados = evaluar(
		respuesta,
		respuesta_correcta
	)

	if puntos_ganados == 10:
		print("🏆 ¡Excelente! Respuesta correcta.")
		puntos += 10

	elif puntos_ganados == 5:
		print("⭐ ¡Casi lo logras! Respuesta aproximada.")
		puntos += 5

	else:
		print("❌ Respuesta incorrecta.")
		vidas -= 1
		print("💡 Respuesta correcta:", respuesta_correcta)

	print("\n⭐ Puntos:", puntos)
	print("❤️ Vidas restantes:", vidas)

	if numero < len(preguntas) and vidas > 0:
		print("\n¡Prepárate para la siguiente pregunta! 🚀")

# 🏁 FIN DEL JUEGO

print("\n===================================")
print("🏁 ¡FIN DEL JUEGO!")
print("===================================")

print("⭐ Puntuación final:", puntos, "/ 50")
print("❤️ Vidas restantes:", vidas)

if puntos >= 40:
	print("🥇 ¡FELICIDADES! Eres un experto.")

elif puntos >= 25:
	print("🥈 ¡Muy bien! Sigue practicando.")

elif puntos >= 10:
	print("🥉 ¡Buen intento! Puedes mejorar.")

else:
	print("💪 ¡No te rindas! Sigue aprendiendo.")

print("\nGracias por jugar Voice Translator Challenge!")
print("===================================")
