def map_voice_style(emotion):

    if emotion in ["joy", "surprise"]:
        return "happy"

    elif emotion == "anger":
        return "angry"

    elif emotion in ["sadness", "fear"]:
        return "sad"

    else:
        return "neutral"