style lt_button is button:
    background Frame(Solid("#191B20"), 8, 8)
    hover_background Frame(Solid("#343943"), 8, 8)
    insensitive_background Frame(Solid("#111216"), 8, 8)

    padding (25, 14)

    xminimum 280

    hover_sound None
    activate_sound None


style lt_button_text is button_text:
    color "#C4C7CE"
    hover_color "#FFFFFF"
    insensitive_color "#666870"

    size 22


style lt_slot_button is button:
    background Frame(Solid("#202228"), 8, 8)
    hover_background Frame(Solid("#383D47"), 8, 8)

    padding (14, 14)


style lt_slot_button_text is button_text:
    color "#E0E0E0"
    hover_color "#FFFFFF"
define config.default_text_cps = 40

screen main_menu():

    tag menu

    on "show" action Play("music", "audio/main_menu.mp3", loop=True)
    on "hide" action Stop("music", fadeout=1.0)


    # Background
    add "images/background_menu.jpeg":
        xysize (config.screen_width, config.screen_height)

    # Logo / Judul
    add "images/logo.png":
        xalign 0.5
        yalign 0.25
        xsize 650

    # Menu navigasi
    vbox:
        xalign 0.5
        yalign 0.68
        spacing 15

        textbutton "NEW GAME":
            style "lt_button"
            action Start()
            xalign 0.5
        
        textbutton "CHAPTER SELECTION":
            style "lt_button"
            action ShowMenu("chapter_selection")
            xalign 0.5


        textbutton "SETTINGS":
            style "lt_button"
            action ShowMenu("preferences")
            xalign 0.5

        textbutton "QUIT":
            style "lt_button"
            action Quit(confirm=True)
            xalign 0.5
screen chapter_selection():

    tag menu

    add "#111318"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000
        ysize 750
        background "#1D1F25"
        padding (50, 40)

        vbox:
            xfill True
            spacing 18

            text "CHAPTER SELECTION":
                size 38
                color "#FFFFFF"
                xalign 0.5

            text "PILIH PERJALANAN RIAN":
                size 15
                color "#888888"
                xalign 0.5

            null height 15

            textbutton "PROLOG — PANGGILAN TENGAH MALAM":
                style "lt_button"
                action [Hide("chapter_selection"), Jump("start")]
                xfill True

            textbutton "ACT 1 — KABUT DI PERON KOSONG":
                style "lt_button"
                action [Hide("chapter_selection"), Jump("chapter_1")]
                xfill True

            textbutton "ACT 2 — GEMA DI GERBONG KOSONG":
                style "lt_button"
                action [Hide("chapter_selection"), Jump("chapter_2")]
                xfill True

            textbutton "ACT 3 — TITIK BALIK":
                style "lt_button"
                action [Hide("chapter_selection"), Jump("chapter_3")]
                xfill True

            textbutton "ENDING":
                style "lt_button"
                action [Hide("chapter_selection"), Jump("ending")]
                xfill True

            null height 10

            textbutton "BACK":
                style "lt_button"
                action ShowMenu("main_menu")
                xalign 0.5


screen preferences():

    tag menu

    add "#111111"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000
        ysize 850
        background "#1D1D1D"
        padding (65, 45)

        vbox:
            xfill True
            spacing 22

            text "SETTINGS":
                size 44
                color "#FFFFFF"
                xalign 0.5

            text "LANGKAH TERAKHIR":
                size 15
                color "#777777"
                xalign 0.5

            null height 10

            text "AUDIO":
                size 23
                color "#FFFFFF"

            null height 5

            hbox:
                xfill True
                ysize 45
                spacing 30

                text "Music Volume":
                    size 20
                    color "#CCCCCC"
                    xsize 220
                    yalign 0.5

                bar:
                    value Preference("music volume")
                    xsize 550
                    ysize 12
                    yalign 0.5
                    left_bar Solid("#AAAAAA")
                    right_bar Solid("#444444")

            hbox:
                xfill True
                ysize 45
                spacing 30

                text "Sound Volume":
                    size 20
                    color "#CCCCCC"
                    xsize 220
                    yalign 0.5

                bar:
                    value Preference("sound volume")
                    xsize 550
                    ysize 12
                    yalign 0.5
                    left_bar Solid("#AAAAAA")
                    right_bar Solid("#444444")

            null height 10

            add Solid("#393939"):
                xsize 870
                ysize 1
            text "DISPLAY":
                size 23
                color "#FFFFFF"

            hbox:
                spacing 15

                textbutton "FULLSCREEN":
                    action Preference("display", "fullscreen")
                    text_size 18
                    text_color "#AAAAAA"
                    text_hover_color "#FFFFFF"
                    background "#333333"
                    hover_background "#505050"
                    padding (25, 14)

                textbutton "WINDOWED":
                    action Preference("display", "window")
                    text_size 18
                    text_color "#AAAAAA"
                    text_hover_color "#FFFFFF"
                    background "#333333"
                    hover_background "#505050"
                    padding (25, 14)

            null height 10

            add Solid("#393939"):
                xsize 870
                ysize 1
            text "GAMEPLAY":
                size 23
                color "#FFFFFF"

            hbox:
                xfill True
                ysize 45
                spacing 30

                text "Text Speed":
                    size 20
                    color "#CCCCCC"
                    xsize 220
                    yalign 0.5

                bar:
                    value Preference("text speed")
                    xsize 550
                    ysize 12
                    yalign 0.5
                    left_bar Solid("#AAAAAA")
                    right_bar Solid("#444444")

            hbox:
                spacing 20

                text "Skip Unread Text":
                    size 20
                    color "#CCCCCC"
                    yalign 0.5

                textbutton "TOGGLE":
                    action Preference("skip", "toggle")
                    text_size 16
                    text_color "#FFFFFF"
                    background "#333333"
                    hover_background "#505050"
                    padding (18, 8)

            null height 10

            textbutton "BACK":
                action ShowMenu("main_menu")
                xalign 0.5
                xsize 220
                text_size 21
                text_color "#FFFFFF"
                text_hover_color "#BBBBBB"
                background "#353535"
                hover_background "#555555"
                padding (15, 12)


transform posisi_kiri:
    zoom 0.5
    xpos 230
    yalign 0.82


transform posisi_kanan:
    zoom 0.5
    xpos 1690
    xanchor 1.0
    yalign 0.82


screen say(who, what):

    window:
        id "window"

        xalign 0.5
        yalign 0.78

        xsize 1100
        padding (40, 30)

        background Frame(
            Solid("#252525CC"),
            30, 30
        )

        vbox:
            spacing 15
            xalign 0.5

            if who is not None:
                text who id "who":
                    size 30
                    color "#FFFFFF"
                    outlines [(2, "#00000055", 0, 0)]
                    xalign 0.5

            text what id "what":
                size 26
                color "#FFFFFF"
                outlines [(2, "#00000055", 0, 0)]
                xmaximum 1020
                text_align 0.5


screen choice(items):

    modal True
    zorder 200

    frame:
        background None
        xalign 0.5
        yalign 0.55
        xsize 1000

        vbox:
            spacing 20
            xalign 0.5

            for i in items:

                textbutton i.caption:
                    style "lt_button"
                    action i.action
                    xsize 900
                    xalign 0.5
                    padding (30, 20)

                    background "#FFFFFF25"
                    hover_background "#FFFFFF55"

                    text_color "#050000"
                    text_hover_color "#282c53"

                    text_size 28
                    text_xalign 0.5
                    text_text_align 0.5


screen character_portrait(image_name, position="left"):

    if position == "left":
        add image_name:
            zoom 0.5
            xalign 0.12
            yalign 1.0

    elif position == "right":
        add image_name:
            zoom 0.5
            xalign 0.88
            yalign 1.0


screen load():

    tag menu

    add "#111111"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1150
        ysize 850
        background "#202020"
        padding (45, 35)

        vbox:
            xfill True
            spacing 20

            text "CONTINUE":
                size 42
                color "#FFFFFF"
                xalign 0.5

            text "PILIH SAVE DATA":
                size 16
                color "#888888"
                xalign 0.5

            grid 2 3:
                xfill True
                spacing 15

                for slot in range(1, 7):

                    button:
                        style "lt_slot_button"
                        xfill True
                        ysize 165
                        padding (12, 12)
                        action FileLoad(slot)

                        hbox:
                            spacing 15

                            add FileScreenshot(slot):
                                xsize 180
                                ysize 115

                            vbox:
                                spacing 10
                                yalign 0.5

                                text "SAVE SLOT [slot]":
                                    size 20
                                    color "#FFFFFF"

                                text FileTime(
                                    slot,
                                    format="%d-%m-%Y  %H:%M",
                                    empty="EMPTY SLOT"
                                ):
                                    size 15
                                    color "#AAAAAA"

            textbutton "BACK":
                style "lt_button"
                action ShowMenu("main_menu")
                xalign 0.5
                xsize 220
                text_size 21
init python:
    if "quick_menu" not in config.overlay_screens:
        config.overlay_screens.append("quick_menu")


screen quick_menu():

    zorder 100

    textbutton "MENU":
        xalign 0.97
        yalign 0.04

        action ShowMenu("game_settings")

        text_size 18
        text_color "#FFFFFF"
        text_hover_color "#BBBBBB"

        background "#252525CC"
        hover_background "#454545"
        padding (22, 12)

screen game_settings():

    tag menu
    modal True

    add "#000000BB"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 750
        ysize 650
        background "#202020"
        padding (55, 45)

        vbox:
            xfill True
            spacing 25

            text "GAME MENU":
                size 42
                color "#FFFFFF"
                xalign 0.5

            text "LANGKAH TERAKHIR":
                size 15
                color "#888888"
                xalign 0.5

            null height 15

            textbutton "TUTORIAL GAME":
                style "lt_button"
                action ShowMenu("game_tutorial")
                xfill True
                text_size 24
                text_color "#FFFFFF"
                text_hover_color "#BBBBBB"
                background "#303030"
                hover_background "#454545"
                padding (20, 18)

            textbutton "PENGATURAN SUARA":
                style "lt_button"
                action ShowMenu("game_audio_settings")
                xfill True
                text_size 24
                text_color "#FFFFFF"
                text_hover_color "#BBBBBB"
                background "#303030"
                hover_background "#454545"
                padding (20, 18)

            textbutton "SIMPAN GAME":
                style "lt_button"
                action ShowMenu("save")
                xfill True
                text_size 24
                text_color "#FFFFFF"
                text_hover_color "#BBBBBB"
                background "#303030"
                hover_background "#454545"
                padding (20, 18)

            textbutton "LANJUTKAN GAME":
                style "lt_button"
                action Return()
                xfill True
                text_size 24
                text_color "#FFFFFF"
                text_hover_color "#BBBBBB"
                background "#303030"
                hover_background "#454545"
                padding (20, 18)

            textbutton "KEMBALI KE MENU UTAMA":
                style "lt_button"
                action MainMenu(confirm=True)
                xfill True
                text_size 24
                text_color "#FFFFFF"
                text_hover_color "#BBBBBB"
                background "#303030"
                hover_background "#454545"
                padding (20, 18)


screen game_tutorial():

    tag menu
    modal True

    add "#000000BB"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 850
        ysize 650
        background "#202020"
        padding (50, 40)

        vbox:
            spacing 22
            xfill True

            text "TUTORIAL GAME":
                size 38
                color "#FFFFFF"
                xalign 0.5

            text "PANDUAN BERMAIN":
                size 18
                color "#999999"

            text "01. Membaca Dialog":
                size 23
                color "#FFFFFF"

            text "Tekan klik kiri atau tombol Enter untuk melanjutkan dialog."

            text "02. Memilih Keputusan":
                size 23
                color "#FFFFFF"

            text "Setiap pilihan dapat memengaruhi jalannya cerita dan hubungan Rian dengan karakter lain."

            text "03. Memahami Cerita":
                size 23
                color "#FFFFFF"

            text "Perhatikan percakapan, lingkungan, dan detail kecil untuk memahami misteri yang terjadi."

            text "04. Menyimpan Permainan":
                size 23
                color "#FFFFFF"

            text "Gunakan menu Save untuk menyimpan progres permainan."

            null height 10

            textbutton "KEMBALI":
                action Return()
                xalign 0.5
                xsize 220
                text_size 21
                text_color "#FFFFFF"
                background "#353535"
                hover_background "#555555"
                padding (15, 10)

screen game_audio_settings():

    tag menu
    modal True

    add "#000000BB"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 800
        ysize 550
        background "#202020"
        padding (50, 40)

        vbox:
            xfill True
            spacing 30

            text "AUDIO SETTINGS":
                size 38
                color "#FFFFFF"
                xalign 0.5

            null height 15

            text "MUSIC VOLUME":
                size 20
                color "#CCCCCC"

            bar:
                value Preference("music volume")
                xfill True
                ysize 15
                left_bar Solid("#AAAAAA")
                right_bar Solid("#444444")

            text "SOUND VOLUME":
                size 20
                color "#CCCCCC"

            bar:
                value Preference("sound volume")
                xfill True
                ysize 15
                left_bar Solid("#AAAAAA")
                right_bar Solid("#444444")

            null height 20

            textbutton "KEMBALI":
                action Return()
                xalign 0.5
                xsize 220
                text_size 21
                text_color "#FFFFFF"
                background "#353535"
                hover_background "#555555"
                padding (15, 10)

screen save():

    tag menu

    add "#111111"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1150
        ysize 850
        background "#202020"
        padding (45, 35)

        vbox:
            xfill True
            spacing 20

            text "SAVE GAME":
                size 42
                color "#FFFFFF"
                xalign 0.5

            text "PILIH SLOT PENYIMPANAN":
                size 16
                color "#888888"
                xalign 0.5

            grid 2 3:
                xfill True
                spacing 15

                for slot in range(1, 7):

                    button:
                        style "lt_slot_button"
                        xfill True
                        ysize 165
                        padding (12, 12)
                        action FileSave(slot)

                        hbox:
                            spacing 15

                            add FileScreenshot(slot):
                                xsize 180
                                ysize 115

                            vbox:
                                spacing 10
                                yalign 0.5

                                text "SAVE SLOT [slot]":
                                    size 20
                                    color "#FFFFFF"

                                text FileTime(
                                    slot,
                                    format="%d-%m-%Y  %H:%M",
                                    empty="EMPTY SLOT"
                                ):
                                    size 15
                                    color "#AAAAAA"

            textbutton "KEMBALI":
                style "lt_button"
                action Return()
                xalign 0.5
                xsize 220
                text_size 21