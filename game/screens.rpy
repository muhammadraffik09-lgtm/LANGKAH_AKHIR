
define config.default_text_cps = 40

screen main_menu():

    tag menu

    on "show" action Play("music", "audio/main_menu.mp3", loop=True)
    on "hide" action Stop("music", fadeout=1.0)


    # Background
    add "images/background_menu.png":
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
            action Start()

        textbutton "CONTINUE":
            action  ShowMenu("load")

        textbutton "CHAPTER SELECTION":
            action Show("chapter_selection")

        textbutton "SETTINGS":
            action ShowMenu("preferences")

        textbutton "QUIT":
            action Quit(confirm=True)

screen chapter_selection():
    tag menu
    add "#1a1a1a"

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20

        text "PILIH CHAPTER" size 40 color "#ffffff" xalign 0.5

        textbutton "Prolog — Panggilan Tengah Malam" action [Hide("chapter_selection"), Jump("start")]
        textbutton "Act 1: Kabut di Peron Kosong" action [Hide("chapter_selection"), Jump("chapter_1")]
        textbutton "Act 2: Gema di Gerbong Kosong" action [Hide("chapter_selection"), Jump("chapter_2")]
        textbutton "Act 3: Titik Balik" action [Hide("chapter_selection"), Jump("chapter_3")]
        textbutton "Ending" action [Hide("chapter_selection"), Jump("ending")]
        
        
        
        textbutton "Kembali" action Return()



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
                    action i.action

                    xsize 900
                    xalign 0.5
                    padding (30, 20)

                    background "#FFFFFF25"
                    hover_background "#FFFFFF55"

                    text_color "#FFFFFF"
                    text_hover_color "#FFFFFF"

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
