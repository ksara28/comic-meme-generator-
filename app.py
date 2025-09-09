from flask import Flask, render_template, jsonify, request
import random
import requests

app = Flask(__name__)

# Fortunes organized by language and theme
fortunes_by_language = {
    "english": {
        "personality": [
            "You are secretly a genius… or just really lucky 😏",
            "Your quirkiness will save the world one day 🥳",
            "You might be a meme in human form 🥔"
        ],
        "love": [
            "Your crush might be thinking of you… or your pizza 🍕",
            "Someone secretly likes your laugh 😍",
            "Your love life is a rollercoaster, enjoy the ride 🎢"
        ]
    },
    "hindi": {
        "personality": [
            "आप बहुत मज़ेदार हैं 😆",
            "आपकी अजीब आदतें किसी दिन दुनिया बचाएंगी 🥳",
            "आप एक इंसान रूपी मीम हो सकते हैं 🥔"
        ],
        "love": [
            "आपका क्रश आपके बारे में सोच सकता है… या आपके पिज़्ज़ा 🍕",
            "कोई चुपचाप आपकी हँसी को पसंद करता है 😍",
            "आपका प्यार जीवन रोमांचक है 🎢"
        ]
    },
    "tamil": {
        "personality": [
            "நீங்கள் ரகசியமாக ஒரு புத்திசாலி 😏",
            "உங்கள் விசித்திரம் ஒரு நாள் உலகத்தை காப்பாற்றும் 🥳",
            "நீங்கள் ஒரு meme போல இருக்கலாம் 🥔"
        ],
        "love": [
            "உங்கள் crush உங்களைப் பற்றி யோசிக்கிறார்களா… அல்லது உங்கள் pizza 🍕",
            "யாரோ உங்கள் சிரிப்பை மறைத்து விரும்புகிறார்கள் 😍",
            "உங்கள் காதல் வாழ்க்கை ஒரு rollercoaster 🎢"
        ]
    },
    "malayalam": {
        "personality": [
            "നീ ഗൂഢമായി ജീനിയസാണ് 😏",
            "നിന്റെ വിചിത്രത ഒരു ദിവസം ലോകം രക്ഷിക്കും 🥳",
            "നീ ഒരു meme പോലെ ആണ് 🥔"
        ],
        "love": [
            "നിന്റെ ക്രഷ് നിന്നെ ചിന്തിക്കാമോ… അല്ലെങ്കിൽ പിസ്സ 🍕",
            "ആരോ നിന്റെ ചിരി ഇഷ്ടപ്പെടുന്നു 😍",
            "നിന്റെ പ്രണയജീവിതം ഒരു റോളർകോസ്റ്റർ 🎢"
        ]
    },
    "kannada": {
        "personality": [
            "ನೀವು ಗುಪ್ತವಾಗಿ ಜೀನಿಯಸ್ 😏",
            "ನಿಮ್ಮ ವಿಚಿತ್ರತೆ ಒಂದು ದಿನ ಲೋಕವನ್ನು ರಕ್ಷಿಸುತ್ತದೆ 🥳",
            "ನೀವು meme ರೂಪದಲ್ಲಿ ಇರಬಹುದು 🥔"
        ],
        "love": [
            "ನಿಮ್ಮ ಕ್ರಷ್ ನಿಮ್ಮ ಬಗ್ಗೆ ಯೋಚಿಸುತ್ತಿದ್ದಾರಾ… ಅಥವಾ ನಿಮ್ಮ ಪಿಜ್ಜಾ 🍕",
            "ಯಾರೋ ನಿಮ್ಮ ನಗುವನ್ನು secretly ಇಷ್ಟಪಡುತ್ತಾರೆ 😍",
            "ನಿಮ್ಮ ಲವ್ ಲೈಫ್ ಒಂದು rollercoaster 🎢"
        ]
    },
    "telugu": {
        "personality": [
            "మీరు రహస్యంగా జీనియస్ 😏",
            "మీ అద్భుతమైన అభిరుచులు ఒక రోజు ప్రపంచాన్ని రక్షిస్తాయి 🥳",
            "మీరు ఒక meme లాంటి వ్యక్తి 🥔"
        ],
        "love": [
            "మీ క్రష్ మీ గురించి ఆలోచిస్తున్నారా… లేదా మీ pizza 🍕",
            "ఎవరో మీ నవ్వును secretly ఇష్టపడుతున్నారు 😍",
            "మీ ప్రేమ జీవితం ఒక rollercoaster 🎢"
        ]
    }
}

# Memes organized by language
memes_by_language = {
    "english": ["https://i.imgflip.com/30b1gx.jpg", "https://i.imgflip.com/26am.jpg"],
    "hindi": ["https://i.imgflip.com/abcd1.jpg", "https://i.imgflip.com/abcd2.jpg"],
    "tamil": ["https://i.imgflip.com/tamil1.jpg", "https://i.imgflip.com/tamil2.jpg"],
    "malayalam": ["https://i.imgflip.com/malayalam1.jpg", "https://i.imgflip.com/malayalam2.jpg"],
    "kannada": ["https://i.imgflip.com/kannada1.jpg", "https://i.imgflip.com/kannada2.jpg"],
    "telugu": ["https://i.imgflip.com/telugu1.jpg", "https://i.imgflip.com/telugu2.jpg"]
}

fallback_memes = ["https://i.imgflip.com/30b1gx.jpg"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_fortune")
def get_fortune():
    theme = request.args.get("theme", "both").lower()
    language = request.args.get("language", "english").lower()

    # Get fortunes based on theme and language
    lang_data = fortunes_by_language.get(language, fortunes_by_language["english"])
    if theme in ["personality", "love"]:
        fortunes = lang_data.get(theme, [])
    else:  # both
        fortunes = lang_data.get("personality", []) + lang_data.get("love", [])

    fortune = random.choice(fortunes) if fortunes else "You are awesome! 😎"

    # Try fetching a meme from Meme API
    try:
        response = requests.get("https://meme-api.com/gimme")
        if response.status_code == 200:
            meme_url = response.json().get("url")
        else:
            meme_url = random.choice(memes_by_language.get(language, fallback_memes))
    except:
        meme_url = random.choice(memes_by_language.get(language, fallback_memes))

    lucky_number = random.randint(1, 99)
    emoji = random.choice(["😂", "🔥", "💡", "🍀", "🥔", "🐱", "🚀", "🌟", "💖"])

    return jsonify({
        "fortune": fortune,
        "meme_url": meme_url,
        "lucky_number": lucky_number,
        "emoji": emoji
    })

if __name__ == "__main__":
    app.run(debug=True)
