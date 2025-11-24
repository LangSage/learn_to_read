from gtts import gTTS  # pip install gTTS
from pathlib import Path
import time

# ============================
# НАСТРОЙКИ
# ============================
LANG = "en"
AUDIO_DIR = Path("audio")  # базовая папка для аудио
SLEEP_BETWEEN = 0.3        # небольшая пауза между запросами, чтобы не спамить


# ============================
# ДАННЫЕ PHONICS — ТОЧНО КАК В HTML
# ============================

PHONICS = {
    "short_a": {
        "label": "short a /æ/",
        "words": ["cat", "dad", "map", "bag", "hat"],
        "sentences": [
            "Sam has a cat.",
            "The cat is on a mat.",
        ],
    },
    "short_e": {
        "label": "short e /e/",
        "words": ["bed", "red", "pen", "leg", "hen"],
        "sentences": [
            "Ben has a red pen.",
            "The hen is in the bed.",
        ],
    },
    "short_i": {
        "label": "short i /ɪ/",
        "words": ["big", "pig", "milk", "fish", "sit"],
        "sentences": [
            "Tim has a big pig.",
            "I sit with a fish.",
        ],
    },
    "short_o": {
        "label": "short o",
        "words": ["dog", "box", "pot", "mom", "sock"],
        "sentences": [
            "A dog is on a box.",
            "Mom has a hot pot.",
        ],
    },
    "short_u": {
        "label": "short u /ʌ/",
        "words": ["sun", "bus", "cup", "mug", "nut"],
        "sentences": [
            "The sun is up.",
            "I sit in the bus with a cup.",
        ],
    },
    "sh": {
        "label": "sh",
        "words": ["ship", "shop", "fish", "dish", "brush"],
        "sentences": [
            "I see a big ship.",
            "The shop has a red dish.",
        ],
    },
    "ch": {
        "label": "ch",
        "words": ["chin", "chip", "lunch", "bench", "chair"],
        "sentences": [
            "The child eats lunch.",
            "I sit on a red chair.",
        ],
    },
    "th": {
        "label": "th",
        "words": ["thin", "thick", "bath", "this", "that"],
        "sentences": [
            "This is a thin pen.",
            "That bath is hot.",
        ],
    },
    "wh": {
        "label": "wh",
        "words": ["what", "when", "where", "which", "white"],
        "sentences": [
            "What is in the white box?",
            "When can we go?",
        ],
    },
    "ck": {
        "label": "ck",
        "words": ["duck", "rock", "sock", "clock", "back"],
        "sentences": [
            "The duck is on a rock.",
            "I have a black sock and a clock.",
        ],
    },
    "ng": {
        "label": "ng",
        "words": ["ring", "song", "long", "king", "sing"],
        "sentences": [
            "I sing a long song.",
            "The king has a gold ring.",
        ],
    },
    "ai": {
        "label": "ai",
        "words": ["rain", "train", "snail", "tail", "sail"],
        "sentences": [
            "It will rain today.",
            "The train is on the rail.",
        ],
    },
}


def tts_to_file(text: str, out_path: Path, lang: str = LANG):
    """
    Сгенерировать аудио для текста и сохранить в файл с помощью gTTS.
    """
    out_path.parent.mkdir(parents=True, exist_ok=True)
    print(f"-> Генерирую: {out_path} | текст: {text!r}")
    try:
        tts = gTTS(text=text, lang=lang)
        tts.save(str(out_path))
        print(f"✅ Saved: {out_path}")
    except Exception as e:
        print(f"❌ ERROR for {out_path}: {e}")
    time.sleep(SLEEP_BETWEEN)


def main():
    print("=== Генерация аудио (gTTS) для всех phonics ===")
    for key, data in PHONICS.items():
        print(f"\n--- {key}: {data.get('label', '')} ---")

        # СЛОВА
        for word in data.get("words", []):
            file_name = f"{key}_{word.lower()}.mp3"
            out_file = AUDIO_DIR / "words" / file_name
            tts_to_file(word, out_file)

        # ПРЕДЛОЖЕНИЯ
        for idx, sentence in enumerate(data.get("sentences", []), start=1):
            file_name = f"{key}_s{idx}.mp3"
            out_file = AUDIO_DIR / "sentences" / file_name
            tts_to_file(sentence, out_file)

    print("\n🎉 Готово! (если были ошибки — смотри выше в логах)")


if __name__ == "__main__":
    main()
