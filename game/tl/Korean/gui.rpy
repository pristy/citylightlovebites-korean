init python early hide:
    old_load_face_kr = renpy.text.font.load_face

    def my_load_face_kr(fn, *args):
        # Keep the music font, symbol font, and phone label FontGroup's Latin face.
        if renpy.game.preferences.language == "Korean" and fn not in (
            "fonts/NotoSansCJKtc-Regular.otf", "DejaVuSans.ttf", "phone/assets/AppLabel-Latin.ttf"
        ):
            fn = "fonts/Pretendard-Medium.otf"
        return old_load_face_kr(fn, *args)

    renpy.text.font.load_face = my_load_face_kr
