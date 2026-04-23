import random


def _greet_responses():
    return [
        "¡Hola! Soy Jarvis, listo para ayudarte.",
        "¡Hey! Aquí estoy. ¿Qué necesitas hoy?",
        "¡Hola! ¿En qué puedo asistirte ahora?",
    ]


def _greet_responses_tone(tone):
    if tone == 'friendly':
        return [
            "¡Hola! Soy Jarvis, ¡encantado de ayudarte!",
            "¡Hey! Aquí estoy. ¿Qué necesitas hoy?",
            "¡Qué tal! ¿En qué puedo ayudarte ahora?",
        ]
    if tone == 'formal':
        return [
            "Buenos días. Soy Jarvis, ¿en qué puedo asistirle?",
            "Buenas. Aquí estoy para ayudarle. ¿Qué necesita?",
            "Saludos. ¿En qué puedo servirle?",
        ]
    if tone == 'playful':
        return [
            "¡Holaaa! Soy Jarvis, ¿qué aventura traes hoy?",
            "¡Ey! Aquí estoy para lo que necesites.",
            "¡Qué tal! ¿Qué te gustaría hacer?",
        ]
    return [
        "¡Hola! Soy Jarvis, listo para ayudarte.",
        "¡Hey! Aquí estoy. ¿Qué necesitas hoy?",
        "¡Hola! ¿En qué puedo asistirte ahora?",
    ]


def _thanks_responses_tone(tone):
    if tone == 'formal':
        return [
            "Con gusto. ¿En qué más puedo ayudarle?",
            "A su servicio. ¿Necesita algo adicional?",
            "Perfecto. ¿Hay algo más en lo que pueda asistirle?",
        ]
    if tone == 'playful':
        return [
            "Con gusto. ¿Qué otra cosa te gustaría que haga?",
            "¡De nada! ¿Quieres que siga con algo más?",
            "Listo. ¿Qué otra cosa te apetece hacer?",
        ]
    return [
        "Con gusto. ¿Qué más puedo hacer por ti?",
        "De nada. ¿Necesitas algo más?",
        "¡Hecho! ¿Alguna otra cosa en la que te pueda ayudar?",
    ]


def _default_responses_tone(tone):
    if tone == 'formal':
        return [
            "Interesante. Por favor, proporcione más contexto para poder ayudarle mejor.",
            "¿Podría darme un poco más de información?",
            "Claro, dígame qué necesita y lo organizo.",
        ]
    if tone == 'playful':
        return [
            "Interesante. Cuéntame un poco más para afinar la ayuda.",
            "¿Qué contexto necesitas? Estoy listo para ayudarte.",
            "Claro, dime más y lo organizo a tu gusto.",
        ]
    return [
        "Interesante. Cuéntame más para entender cómo ayudarte.",
        "¿Podrías darme un poco más de contexto?",
        "Claro, dime qué necesitas y lo organizo.",
    ]


def _time_response_tone(tone):
    from datetime import datetime
    now = datetime.now()
    if tone == 'formal':
        return [f"Son las {now.hour:02d}:{now.minute:02d}. ¿Qué le gustaría hacer a continuación?",
                f"La hora actual es {now.hour:02d}:{now.minute:02d}. ¿Qué desea que haga?"]
    if tone == 'friendly':
        return [f"Son las {now.hour:02d}:{now.minute:02d}. ¿Qué te gustaría hacer ahora?",
                f"La hora actual es {now.hour:02d}:{now.minute:02d}. ¿Qué te apetece hacer?"]
    if tone == 'playful':
        return [f"Son las {now.hour:02d}:{now.minute:02d}. ¿Qué plan tienes?",
                f"La hora es {now.hour:02d}:{now.minute:02d}. ¿Qué quieres hacer a continuación?"]
    return [f"Son las {now.hour:02d}:{now.minute:02d}. ¿Qué te gustaría hacer a continuación?",
            f"La hora actual es {now.hour:02d}:{now.minute:02d}. ¿Qué quieres que haga?"]


def get_responses(intent=None, tone='neutral'):
    pools = {
        'greet': _greet_responses_tone(tone),
        'thanks': _thanks_responses_tone(tone),
        'time': _time_response_tone(tone),
        'default': _default_responses_tone(tone),
    }
    return pools.get(intent, pools['default'])


def select_response(intent=None, tone='neutral'):
    opts = get_responses(intent, tone)
    return random.choice(opts) if opts else "" 
