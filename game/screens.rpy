################################################################################
## Initialization
################################################################################

init offset = -1


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)
    xsize 439

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_idle_bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_idle_thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):
    style_prefix "say"

    if getattr(store, "_coastline_party_rollback", False):
        key "rollback" action Rollback(greedy=False)

    window:
        id "window"
        background Transform(style.window.background, alpha=persistent.dialogueBoxOpacity)
        if who is not None:

            window:
                id "namebox"
                background Transform(style.namebox.background, alpha=persistent.dialogueBoxOpacity)
                style "namebox"
                text who id "who":
                    kerning 2.5

        text what id "what"

    if gui.use_side_image:
        add "gui/empty_side.png" xpos 328 yanchor -573 ypos 27

    ## If there's a side image, display it above the text. Do not display on the
    ## phone variant - there's no room.
    if not renpy.variant("small") and gui.use_side_image:
        add SideImage() xpos 328 yanchor -573 ypos 27

    if what:
        key "K_F6" action Preference("auto-forward", "toggle")

        # Story scenes that hide the quick menu still need an Auto control.
        if not quick_menu and not coast6_story_sidebar_active():
            imagebutton:
                id "dialogue_auto_forward"
                xpos 8
                yalign 0.5
                auto "gui/button/quick_menu/auto_%s.png"
                selected_idle "gui/button/quick_menu/auto_hover.png"
                action Preference("auto-forward", "toggle")
                tooltip __("Toggle Auto-Forward")
                alt __("Toggle Auto-Forward")

## Make the namebox available for styling through the Character object.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=False)
    xalign gui.name_xalign
    outlines [(2, "#000000", 0, 0)]
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")
    outlines [(2, "#000000", 0, 0)]
    color "#ffffff"
    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos


## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt, confirm_hint=None):
    style_prefix "input"

    window:

        vbox:
            xalign gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"
            if confirm_hint:
                null height 12
                text confirm_hint id "name_confirm_hint" size 22 color "#ffe4ae"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice


transform choice_hover_bob:
    on hover:
        linear 0.1 yoffset -5
    on idle:
        linear 0.1 yoffset 0

# Define the choice screen with dynamic column layout
screen choice(items):
    style_prefix "choice"

    # Add a transparent container to apply right alignment and margins
    frame:
        xalign 1.0  # Align the entire choice menu to the right
        yalign 0.1  # Add a margin to the top
        xpadding 20  # Right margin
        ypadding 20  # Bottom margin
        background None  # Set frame background to transparent

        # Use a vbox if there are six or fewer items, otherwise use a grid
        if len(items) <= 8:
            vbox:
                style "choice_vbox"
                spacing gui.choice_spacing

                # Display choices in a single column
                for i in items:
                    textbutton i.caption action i.action:
                        style "choice_button"
                        at choice_hover_bob
                        xalign 0.5  # Center align horizontally within the button
                        yalign 0.5  # Center align vertically within the button
        else:
            grid 2 int((len(items) + 1) / 2):  # Set 2 columns with calculated rows
                spacing gui.choice_spacing

                # Display choices in two columns
                for i in items:
                    textbutton i.caption action i.action:
                        style "choice_button"
                        at choice_hover_bob
                        xalign 0.5  # Center align horizontally within the button
                        yalign 0.5  # Center align vertically within the button

# Define the choice_vbox style
style choice_vbox:
    xalign 1.0  # Align to the right side of the screen
    spacing gui.choice_spacing

# Define the choice_button style
style choice_button is button:
    left_padding 20  # Adjust left padding as needed
    right_padding 20  # Adjust right padding as needed
    top_padding 10   # Adjust top padding as needed
    bottom_padding 10  # Adjust bottom padding as needed
    xalign 0.5   # Center align text horizontally
    yalign 0.5   # Center align text vertically
    xminimum 300  # Set minimum width of the button
    yminimum 50   # Set minimum height of the button
    background Frame("gui/season1/button/select_button_idle.png", 20, 20)  # Replace with your background image
    hover_background Frame("gui/season1/button/select_button_hover_bg.png", 20, 20)  # Hover background image

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    color "#FFFFFF"  # Set text color to white
    outlines [(2, "#000000", 0, 0)]  # Add black outline with thickness 2


## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu(coast6_override=False):

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu and not in_sandbox:
        hbox:
            style_prefix "quick"
            xalign 0.5
            yalign 1.0
            spacing 10

            imagebutton:
                auto "gui/button/quick_menu/history_%s.png"
                action ShowMenu('history')
                tooltip __("History")

            imagebutton:
                auto "gui/button/quick_menu/skip_%s.png"
                action Skip() alternate Skip(fast=True, confirm=True)
                tooltip __("Skip")

            imagebutton:
                auto "gui/button/quick_menu/auto_%s.png"
                action Preference("auto-forward", "toggle")
                tooltip __("Toggle Auto-Forward")

            imagebutton:
                auto "gui/button/quick_menu/save_%s.png"
                action ShowMenu('save')
                tooltip __("Save")

            imagebutton:
                auto "gui/button/quick_menu/load_%s.png"
                action ShowMenu('load')
                tooltip __("Load")

            imagebutton:
                auto "gui/button/quick_menu/qs_%s.png"
                action QuickSave()
                tooltip __("Quick Save")

            imagebutton:
                auto "gui/button/quick_menu/ql_%s.png"
                action QuickLoad()
                tooltip __("Quick Load")

            imagebutton:
                auto "gui/button/quick_menu/settings_%s.png"
                action [SetVariable("preferences_return_to_main_menu", False), ShowMenu('preferences')]
                tooltip __("Settings")
    elif in_sandbox and (quick_menu or coast6_override):
        $ _show_task_tracker = not coast6_override and tracked_task_panel_is_available()
        if _show_task_tracker:
            use tracked_task_panel()

        vbox:
            xalign 0.0
            yalign 0.3  # This aligns the box to the bottom
            spacing 5  # Adjust spacing between buttons as needed

            if _show_task_tracker:
                use tracked_task_quick_button()

            imagebutton:
                auto "gui/button/quick_menu/history_%s.png"
                action ShowMenu('history')
                tooltip __("History")

            imagebutton:
                auto "gui/button/quick_menu/qs_%s.png"
                action QuickSave()
                tooltip __("Quick Save")

            imagebutton:
                auto "gui/button/quick_menu/ql_%s.png"
                action QuickLoad()
                tooltip __("Quick Load")

            imagebutton:
                auto "gui/button/quick_menu/auto_%s.png"
                action Preference("auto-forward", "toggle")
                tooltip __("Toggle Auto-Forward")

            imagebutton:
                auto "gui/button/quick_menu/skip_%s.png"
                action Skip() alternate Skip(fast=True, confirm=True)
                tooltip __("Skip")

            imagebutton:
                auto "gui/button/quick_menu/save_%s.png"
                action ShowMenu('save')
                tooltip __("Save")

            imagebutton:
                auto "gui/button/quick_menu/load_%s.png"
                action ShowMenu('load')
                tooltip __("Load")


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
screen coast6_story_sidebar():
    zorder 125
    if not quick_menu and coast6_story_sidebar_visible():
        use quick_menu(coast6_override=True)

init python:
    config.overlay_screens.append("quick_menu")
    config.overlay_screens.append("coast6_story_sidebar")

default quick_menu = True
default preferences_return_to_main_menu = False

style quick_button is default
style quick_button_text is button_text

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.button_text_properties("quick_button")


################################################################################
## Main and Game Menu Screens
################################################################################

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

screen navigation(current_menu_title=None):

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.35

        spacing gui.navigation_spacing

        # if main_menu:
            
            # imagebutton:
            #     auto "gui/button/navigation/start_%s.png"
            #     foreground Text(_("Start"), style ="navigation_btn")
            #     hover_foreground Text(_("Start"), style ="navigation_btn_hover")
            #     action Start()
            # imagebutton:
            #     auto "gui/button/navigation/gallery_%s.png"
            #     foreground Text(_("Memory"), style ="navigation_btn")
            #     hover_foreground Text(_("Memory"), style ="navigation_btn_hover")
            #     action ShowMenu("gallery_main")

        if not main_menu:

            imagebutton:
                auto "gui/button/navigation/history_%s.png"
                foreground Text(_("History"), style ="navigation_btn")
                hover_foreground Text(_("History"), style ="navigation_btn_hover")
                selected_idle_foreground Text(_("History"), style ="navigation_btn_hover")
                selected current_menu_title == _("History")
                action ShowMenu("history")

            imagebutton:
                auto "gui/button/navigation/save_%s.png"
                foreground Text(_("Save"), style ="navigation_btn")
                hover_foreground Text(_("Save"), style ="navigation_btn_hover")
                selected_idle_foreground Text(_("Save"), style ="navigation_btn_hover")
                selected current_menu_title == _("Save")
                action ShowMenu("save")

            imagebutton:
                auto "gui/button/navigation/load_%s.png"
                foreground Text(_("Load"), style ="navigation_btn")
                hover_foreground Text(_("Load"), style ="navigation_btn_hover")
                selected_idle_foreground Text(_("Load"), style ="navigation_btn_hover")
                selected current_menu_title == _("Load")
                action ShowMenu("load")

        if main_menu:

            imagebutton:
                auto "gui/button/navigation/load_%s.png"
                foreground Text(_("Load"), style ="navigation_btn")
                hover_foreground Text(_("Load"), style ="navigation_btn_hover")
                selected_idle_foreground Text(_("Load"), style ="navigation_btn_hover")
                selected current_menu_title == _("Load")
                action [SetVariable("preferences_return_to_main_menu", True), ShowMenu("load")]

        imagebutton:
                auto "gui/button/navigation/preferences_%s.png"
                foreground Text(_("Settings"), style ="navigation_btn")
                hover_foreground Text(_("Settings"), style ="navigation_btn_hover")
                selected_idle_foreground Text(_("Settings"), style ="navigation_btn_hover")
                selected current_menu_title == _("Settings")
                action [SetVariable("preferences_return_to_main_menu", main_menu), ShowMenu("preferences")]

        if _in_replay:
            imagebutton:
                auto "gui/button/navigation/return_%s.png"
                foreground Text(_("End Replay"), style ="navigation_btn")
                hover_foreground Text(_("End Replay"), style ="navigation_btn_hover")
                selected_idle_foreground Text(_("End Replay"), style ="navigation_btn_hover")
                action EndReplay(confirm=True)

        # imagebutton:
        #         auto "gui/button/navigation/about_%s.png"
        #         foreground Text(_("About"), style ="navigation_btn")
        #         hover_foreground Text(_("About"), style ="navigation_btn_hover")
        #         selected_idle_foreground Text(_("About"), style ="navigation_btn_hover")
        #         action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## Help isn't necessary or relevant to mobile devices.
            imagebutton:
                auto "gui/button/navigation/help_%s.png"
                foreground Text(_("Help"), style ="navigation_btn")
                hover_foreground Text(_("Help"), style ="navigation_btn_hover")
                selected_idle_foreground Text(_("Help"), style ="navigation_btn_hover")
                selected current_menu_title == _("Help")
                action ShowMenu("help")

        # if renpy.variant("pc") and main_menu:

        #     ## The quit button is banned on iOS and unnecessary on Android and
        #     ## Web.
        #     textbutton _("Quit") action Quit(confirm=not main_menu)

    vbox:
        yalign 0.95
        xpos gui.navigation_xpos
        if not main_menu:
            imagebutton:
                    auto "gui/button/navigation/mainmenu_%s.png"
                    foreground Text(_("Title"), style ="navigation_btn")
                    hover_foreground Text(_("Title"), style ="navigation_btn_hover")
                    action MainMenu()

        if main_menu:

            # if gallery.enabled:
            #     imagebutton:
            #         auto "gui/button/navigation/gallery_%s.png"
            #         foreground Text(_("Gallery"), style ="navigation_btn")
            #         hover_foreground Text(_("Gallery"), style ="navigation_btn_hover")
            #         selected_idle_foreground Text(_("Gallery"), style ="navigation_btn_hover")
            #         action ShowMenu("auto_gallery")

            if music_room.enabled:
                imagebutton:
                    auto "gui/button/navigation/music_room_%s.png"
                    foreground Text(_("Music"), style ="navigation_btn")
                    hover_foreground Text(_("Music"), style ="navigation_btn_hover")
                    selected_idle_foreground Text(_("Music"), style ="navigation_btn_hover")
                    action ShowMenu("music_room")

            ## The quit button is banned on iOS and unnecessary on Android and
            ## Web.
            # if renpy.variant("pc"):
            #     imagebutton:
            #         auto "gui/button/navigation/quit_%s.png"
            #         foreground Text(_("Quit"), style ="navigation_btn")
            #         hover_foreground Text(_("Quit"), style ="navigation_btn_hover")
            #         selected_idle_foreground Text(_("Quit"), style ="navigation_btn_hover")
            #         action Quit(confirm=True)
        imagebutton:
            auto "gui/button/navigation/return_%s.png"
            foreground Text(_("Return"), style ="navigation_btn")
            hover_foreground Text(_("Return"), style ="navigation_btn_hover")
            action If(
                main_menu and preferences_return_to_main_menu,
                [SetVariable("preferences_return_to_main_menu", False), ShowMenu("main_menu")],
                Return()
            )
style navigation_button is gui_button
# style navigation_button_text is gui_button_text
# style navigation_button_text

style navigation_btn_hover:
    color "#fff"
    xoffset 100
    yoffset 25

style navigation_btn:
    xoffset 100
    yoffset 25
    # size 24

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.button_text_properties("navigation_button")


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu
image main_menu_bg1_video = Movie(size=(1920, 1080), play="images/season1/menu_bg/menu_bg1.webm", loop=True, start_image="images/season1/menu_bg/menu_bg1.webp")
image main_menu_bg3_video = Movie(size=(1920, 1080), play="images/season1/menu_bg/menu_bg3.webm", loop=True, start_image="images/season1/menu_bg/menu_bg3.webp")
image main_menu_bg4_video = Movie(size=(1920, 1080), play="images/season1/menu_bg/menu_bg4.webm", loop=True, start_image="images/season1/menu_bg/menu_bg4.webp")
image main_menu_bg6_video = Movie(size=(1920, 1080), play="images/season1/menu_bg/menu_bg6.webm", loop=True, start_image="images/season1/menu_bg/menu_bg6.webp")
image main_menu_bg9_video = Movie(size=(1920, 1080), play="images/season1/menu_bg/menu_bg9.webm", loop=True, start_image="images/season1/menu_bg/menu_bg9.webp")

## 1. Your background list (keep as-is)
define main_menu_bgs = [
    "main_menu_bg1_video",
    "images/season1/menu_bg/menu_bg2.webp",
    "main_menu_bg3_video",
    "main_menu_bg4_video",
    "main_menu_bg6_video",
    "images/season1/menu_bg/menu_bg7.webp",
    "images/season1/menu_bg/menu_bg8.webp",
    "main_menu_bg9_video",

]

## 2. Smooth background cycle + slow zoom (no glitches)
image main_menu_background:
    parallel:
        block:
            zoom 1.0
            linear 74.0 zoom 1.15
            repeat

    parallel:
        block:
            main_menu_bgs[0] with Dissolve(1.5)
            pause 10
            main_menu_bgs[1] with Dissolve(1.5)
            pause 8
            main_menu_bgs[2] with Dissolve(1.5)
            pause 10
            main_menu_bgs[3] with Dissolve(1.5)
            pause 10
            main_menu_bgs[4] with Dissolve(1.5)
            pause 10
            main_menu_bgs[5] with Dissolve(1.5)
            pause 8
            main_menu_bgs[6] with Dissolve(1.5)
            pause 8
            main_menu_bgs[7] with Dissolve(1.5)
            pause 10
            repeat

## 3. Dark overlay on hover
transform hover_dim:
    alpha 0.0
    on hover:
        linear 0.4 alpha 0.4
    on idle:
        linear 0.6 alpha 0.0

## 4. Shake animation when hovered
transform button_shake_hover:
    subpixel True

    on hover:
        linear 0.04 xoffset -4
        linear 0.04 xoffset 4
        linear 0.04 xoffset -4
        linear 0.04 xoffset 4
        linear 0.04 xoffset 0

    on idle:
        # Make sure it snaps back when not hovered
        linear 0.05 xoffset 0

transform icon_bob:
    subpixel True

    on hover:
        block:
            linear 0.20 yoffset -4
            linear 0.20 yoffset 0
            repeat

    on idle:
        linear 0.20 yoffset 0

    on insensitive:
        linear 0.20 yoffset 0

default main_menu_update_116_expanded = False


screen main_menu_update_116():
    $ update_title = __(SEASON1_UPDATE_119_TITLE)
    $ update_toggle = __("COLLAPSE  ^") if main_menu_update_116_expanded else __("EXPAND  v")

    frame at (CurriedRoundedCorners(radius=20), Flatten):
        xpos 1275
        ypos 190
        xsize 600
        background Solid("#0a0f18e8" if main_menu_update_116_expanded else "#0a0f18ce")
        padding (0, 0)

        vbox:
            xfill True

            button:
                xfill True
                ysize 72
                background Solid("#171e2ad8")
                hover_background Solid("#222d3de8")
                action ToggleVariable("main_menu_update_116_expanded")

                fixed:
                    xfill True
                    yfill True

                    frame at (CurriedRoundedCorners(radius=8), Flatten):
                        xpos 20
                        yalign 0.5
                        background Solid("#ffd15a")
                        padding (10, 4)
                        text _("NEW") size 17 bold True color "#0b0d12" outlines [(1, "#ffffff55", 0, 0)]

                    text update_title:
                        xpos 88
                        yalign 0.5
                        size 28
                        bold True
                        color "#ffffff"
                        outlines [(1, "#00000088", 0, 1)]

                    text update_toggle:
                        xalign 1.0
                        xoffset -22
                        yalign 0.5
                        size 18
                        bold True
                        color "#efc66f"

            if main_menu_update_116_expanded:
                frame:
                    xfill True
                    ysize 680
                    background Solid("#0a0f1800")
                    padding (24, 18, 24, 22)

                    viewport:
                        id "main_menu_update_116_viewport"
                        xfill True
                        yfill True
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        vscrollbar_unscrollable "hide"

                        vbox:
                            xsize 520
                            spacing 9

                            text __(SEASON1_UPDATE_119_SCHEDULE):
                                id "main_menu_update_119_schedule"
                                size 20
                                bold True
                                line_spacing 6
                                color "#ffffff"
                                xmaximum 520

                            text __(SEASON1_UPDATE_119_INTRO):
                                size 20
                                line_spacing 6
                                color "#ffffff"
                                xmaximum 520

                            add Solid("#ffd15a") xsize 520 ysize 2

                            for update_section_heading, update_section_body in SEASON1_UPDATE_119_SECTIONS:
                                text __(update_section_heading):
                                    size 22
                                    bold True
                                    color "#ffd15a"
                                    xmaximum 520

                                text __(update_section_body):
                                    size 20
                                    line_spacing 6
                                    color "#ffffff"
                                    xmaximum 520

## 5. MAIN MENU — final version with working shake
screen main_menu():
    tag menu
    modal False

    add "main_menu_background"
    add Solid("#00000000") at hover_dim

    ## Logo
    add "gui/season1/logo.png" xpos 80 ypos 40

    ## Buttons with shake effect
    vbox:
        xpos 120 ypos 520 spacing 10

        textbutton _("New Game") at button_shake_hover:
            idle_background "gui/season1/button/select_button_idle.png"
            hover_background "gui/season1/button/select_button_hover_bg.png"
            action Start()
            xsize 500 ysize 100
            text_size 38
            text_color "#ffffff"
            text_outlines [(4, "#000000", 2, 2)]
        

        textbutton _("Continue") at button_shake_hover:
            idle_background "gui/season1/button/select_button_idle.png"
            hover_background "gui/season1/button/select_button_hover_bg.png"
            action [SetVariable("preferences_return_to_main_menu", True), ShowMenu("load")]
            xsize 500 ysize 100
            text_size 38
            text_color "#ffffff"
            text_outlines [(4, "#000000", 2, 2)]


        textbutton _("Memory") at button_shake_hover:
            idle_background "gui/season1/button/select_button_idle.png"
            hover_background "gui/season1/button/select_button_hover_bg.png"
            action [SetVariable("preferences_return_to_main_menu", False), ShowMenu("gallery_main", _transition=slideleft)]
            xsize 500 ysize 100
            text_size 38
            text_color "#ffffff"
            text_outlines [(4, "#000000", 2, 2)]


    textbutton _("Official Guide"):
        id "main_menu_official_guide"
        xalign 1.0 xoffset -45 ypos 12
        style "official_guide_control"
        text_style "official_guide_control_text"
        action ShowMenu("official_guide")

    ## Social icons
    hbox:
        xpos 1635 ypos 80 spacing 30
        imagebutton idle "gui/season1/steam_idle.png"      hover "gui/season1/steam_hover.png"      action OpenURL("https://store.steampowered.com/publisher/NaugtyobaGameStudio")
        imagebutton idle "gui/season1/discord_icon_idle.png" hover "gui/season1/discord_icon_hover.png" action OpenURL("https://discord.gg/35NgUjHkFS")
        imagebutton:
            id "main_menu_bilibili"
            idle "gui/season1/bilibili_icon_idle.png"
            hover "gui/season1/bilibili_icon_hover.png"
            action OpenURL("https://space.bilibili.com/3546712681483169")
            alt __("Bilibili")
            tooltip __("Bilibili")

    if not renpy.variant("small"):
        use main_menu_update_116

    ## Version
    text _("Season 1 - ") + config.version xpos 80 ypos 1030 color "#ffffff" size 28 outlines [(2, "#000", 0, 0)]
    
    # --- Tooltips above each icon ---
    $ tt = GetTooltip()
    if tt == __("Bilibili"):
        frame:
            style "tooltip_frame"
            xpos 1860 xanchor 0.5 ypos 158
            text tt style "tooltip_text"

    elif tt in (_("Mute"), _("Unmute")):
        frame:
            style "tooltip_frame"
            xalign 0.85      # above mute icon (left-most)
            yalign 0.86
            text tt style "tooltip_text"

    elif tt == _("Settings"):
        frame:
            style "tooltip_frame"
            xalign 0.91      # above settings icon (middle)
            yalign 0.86
            text tt style "tooltip_text"

    elif tt == _("Quit Game"):
        frame:
            style "tooltip_frame"
            xalign 0.99      # above quit icon (right-most)
            yalign 0.86
            text tt style "tooltip_text"

    # Decide what the mute tooltip should say
    $ mute_tt = _("Unmute") if preferences.get_mute("main") else _("Mute")

    ## Bottom-right: mute / settings / quit (with background)
    frame:
        style "icon_panel_frame"
        xalign 0.98      # true bottom-right
        yalign 0.96

        hbox:
            spacing 38

            # --- Mute toggle (icon changes by mute state) ---
            imagebutton at icon_bob:
                idle ConditionSwitch(
                    "preferences.get_mute('main')", "gui/season1/icons/mute_on_idle_white.png",   # muted
                    "True",                                "gui/season1/icons/mute_off_idle_white.png" # sound on
                )
                hover ConditionSwitch(
                    "preferences.get_mute('main')", "gui/season1/icons/mute_on_idle_white.png",
                    "True",                                "gui/season1/icons/mute_off_idle_white.png"
                )
                action Preference("all mute", "toggle")
                # Tooltip: show what clicking will do
                tooltip mute_tt

            # --- Settings / preferences ---
            imagebutton at icon_bob:
                idle "gui/season1/icons/settings_idle_white.png"
                hover "gui/season1/icons/settings_idle_white.png"
                action [SetVariable("preferences_return_to_main_menu", True), ShowMenu("preferences")]
                tooltip _("Settings")

            # --- Quit game ---
            imagebutton at icon_bob:
                idle "gui/season1/icons/quit_idle_white.png"
                hover "gui/season1/icons/quit_idle_white.png"
                action Quit(confirm=True)
                tooltip _("Quit Game")

style tooltip_frame is frame:
    background "#000C"      # semi-transparent black
    padding (10, 6)

style tooltip_text is text:
    size 24
    color "#ffffff"

style icon_panel_frame is frame:
    background Frame("gui/season1/button/icon_bg_black.png", 12, 12)  # your panel PNG
    padding (16, 10)
    xminimum 0
    yminimum 0

style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the background, title, and navigation.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid". When
## this screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.

screen game_menu(title, scroll=None, yinitial=0.0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    # else:
    #     add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Reserve space for the navigation section.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        transclude

                else:

                    transclude

    use navigation(title)

    # textbutton _("Return"):
    #     style "return_button"

    #     action Return()
    hbox:
        xpos 365
        yalign 0.10
        spacing 30
        add "gui/icons/{}.png".format(title) yalign 0.5
        label title.upper()

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin -30
    right_margin 30
    top_margin 20

style game_menu_viewport:
    xsize 1150

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label_text:
    size 70
    color gui.accent_color
    kerning 10
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

screen about():

    tag menu

    ## This use statement includes the game_menu screen inside this one. The
    ## vbox child is then included inside the viewport inside the game_menu
    ## screen.
    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Version [config.version!t]\n")

            ## gui.about is usually set in options.rpy.
            if gui.about:
                text "[gui.about!t]\n"

style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## Load and Save screens #######################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Save"))


screen load():

    tag menu

    use file_slots(_("Load"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use game_menu(title):

        fixed:
            xpos -150
            
            ## This ensures the input will get the enter event before any of the
            ## buttons do.
            order_reverse True

            ## The page name, which can be edited by clicking on a button.
            button:
                ypos 55
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## The grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1  # Simple int; Ren'Py handles page implicitly

                    button:
                        action FileAction(slot)
                        clipping True  # FIXED: Crops to white slot bounds

                        has vbox  # Vertical stack: screenshot + centered texts below
                        xalign 0.5 yalign 0.5  # Center entire stack horizontally

                        # Screenshot: Horizontally centered, top of stack
                        add FileScreenshot(slot) xalign 0.5 yoffset 15

                        # Texts: Centered under screenshot in hbox
                        hbox:
                            xalign 0.42 yoffset 0  # FIXED: Center hbox under screenshot
                            spacing 5

                            text FileTime(slot, format=_("{#file_time}%a, %B %d %Y, %H:%M"), empty=_("empty slot")):
                                style "slot_time_text"
                                size 14
                                line_spacing 1.0
                                xmaximum 0.8  # FIXED: Wrap if long
                                text_align 0.5  # FIXED: Center text within its space

                            text FileSaveName(slot):
                                style "slot_name_text"
                                size 12
                                line_spacing 1.0
                                xmaximum 0.8
                                text_align 0.5  # FIXED: Center text within its space

                        # FIXED: Overlay for delete button (top-right above screenshot, sized for 80px PNG)
                        if FileLoadable(slot) and FileTime(slot, empty=""):
                            fixed:
                                pos (1.0, 0.0)
                                anchor (1.0, 0.0)

                                imagebutton:
                                    idle "gui/delete_idle.png"
                                    hover "gui/delete_hover.png"
                                    xoffset 25 yoffset -5 
                                    xsize 40 ysize 40 
                                    sensitive True
                                    action FileDelete(slot)
                                    tooltip _("Delete this save")
                                    focus_mask None

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages. (Unchanged)
            hbox:
                style_prefix "page"

                xalign 0.5
                yalign 0.96

                spacing gui.page_spacing

                imagebutton:
                    auto "gui/button/page_number_%s.png"
                    foreground Text(_("<"),style="pg_num_idle")
                    hover_foreground Text(_("<"),style="pg_num_hover")
                    selected_foreground Text(_("<"),style="pg_num_hover") 
                    selected_idle_foreground Text(_("<"),style="pg_num_hover") 
                    insensitive_foreground Text(_("<"),style="pg_num_insensitive") 
                    action FilePagePrevious()

                if config.has_autosave:
                    imagebutton:
                        auto "gui/button/page_number_%s.png"
                        foreground Text(_("{#auto_page}A"),style="pg_num_idle")
                        hover_foreground Text(_("{#auto_page}A"),style="pg_num_hover")
                        selected_foreground Text(_("{#auto_page}A"),style="pg_num_hover") 
                        selected_idle_foreground Text(_("{#auto_page}A"),style="pg_num_hover") 
                        action FilePage("auto")

                if config.has_quicksave:
                    imagebutton:
                        auto "gui/button/page_number_%s.png"
                        foreground Text(_("{#quick_page}Q"),style="pg_num_idle")
                        hover_foreground Text(_("{#quick_page}Q"),style="pg_num_hover")
                        selected_foreground Text(_("{#quick_page}Q"),style="pg_num_hover") 
                        selected_idle_foreground Text(_("{#quick_page}Q"),style="pg_num_hover") 
                        action FilePage("quick")

                ## range(1, 10) gives the numbers from 1 to 9.
                for page in range(1, 10):

                    imagebutton:
                        auto "gui/button/page_number_%s.png"
                        foreground Text(_("{}".format(page)), style="pg_num_idle")
                        hover_foreground Text(_("{}".format(page)), style="pg_num_hover")
                        selected_foreground Text(_("{}".format(page)), style="pg_num_hover")
                        selected_idle_foreground Text(_("{}".format(page)), style="pg_num_hover")
                        action FilePage(page)
                        
                imagebutton:
                    auto "gui/button/page_number_%s.png"
                    foreground Text(_(">"),style="pg_num_idle")
                    hover_foreground Text(_(">"),style="pg_num_hover")
                    selected_foreground Text(_(">"),style="pg_num_hover") 
                    selected_idle_foreground Text(_(">"),style="pg_num_hover") 
                    insensitive_foreground Text(_(">"),style="pg_num_insensitive") 
                    action FilePageNext()

style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style pg_num_idle:
    yoffset 15
    xoffset 28
    color gui.interface_text_color

style pg_num_insensitive:
    yoffset 15
    xoffset 28
    color "#aaa"

style pg_num_hover:
    yoffset 15
    xoffset 28
    color "#fff"

style page_label:
    xpadding 75
    ypadding 5

style page_label_text:
    text_align 0.5
    layout "subtitle"

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.button_text_properties("page_button")
    size 30

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.button_text_properties("slot_button")
    xoffset 25
    yoffset 25


## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Settings"), scroll="viewport"):

        vbox:
            xoffset 65
            yoffset 40
            hbox:
                # spacing 
                box_wrap True

                vbox:
                    style_prefix "radio"
                    if renpy.variant("pc") or renpy.variant("web"):

                        label _("DISPLAY")
                        imagebutton:
                            auto "gui/button/radio_%s_background.png"
                            foreground Text(_("Window"), style="custom_btn_txt")
                            hover_foreground Text(_("Window"), style="custom_btn_txt_hover")
                            action Preference("display", "window")

                        imagebutton:
                            auto "gui/button/radio_%s_background.png"
                            foreground Text(_("Fullscreen"), style="custom_btn_txt")
                            hover_foreground Text(_("Fullscreen"), style="custom_btn_txt_hover")
                            action Preference("display", "fullscreen")

                    if renpy.variant("touch"):
                        label _("ROLLBACK SIDE")
                        imagebutton:
                            auto "gui/button/radio_%s_background.png"
                            foreground Text(_("Disable"), style="custom_btn_txt")
                            hover_foreground Text(_("Disable"), style="custom_btn_txt_hover")
                            action Preference("rollback side", "disable")

                        imagebutton:
                            auto "gui/button/radio_%s_background.png"
                            foreground Text(_("Left"), style="custom_btn_txt")
                            hover_foreground Text(_("Left"), style="custom_btn_txt_hover")
                            action Preference("rollback side", "left")

                        imagebutton:
                            auto "gui/button/radio_%s_background.png"
                            foreground Text(_("Right"), style="custom_btn_txt")
                            hover_foreground Text(_("Right"), style="custom_btn_txt_hover")
                            action Preference("rollback side", "right")

                    null height 12
                    label _("Chinese Voice in Select Scenes")
                    imagebutton:
                        id "dialogue_voice_toggle"
                        auto "gui/button/radio_%s_background.png"
                        foreground Text(_("Voice: Off") if preferences.get_mute("voice") else _("Voice: On"), style="custom_btn_txt")
                        hover_foreground Text(_("Voice: Off") if preferences.get_mute("voice") else _("Voice: On"), style="custom_btn_txt_hover")
                        alt (__("Voice: Off") if preferences.get_mute("voice") else __("Voice: On"))
                        action Preference("voice mute", "toggle")
                        selected not preferences.get_mute("voice")

                    use route_cg_quality_preferences


                vbox:
                    style_prefix "radio"
                    label _("SKIP")
                    imagebutton:
                        auto "gui/button/radio_%s_background.png"
                        foreground Text(_("Unseen Text"), style="custom_btn_txt")
                        hover_foreground Text(_("Unseen Text"), style="custom_btn_txt_hover")
                        action Preference("skip", "toggle")

                    imagebutton:
                        auto "gui/button/radio_%s_background.png"
                        foreground Text(_("After Choices"), style="custom_btn_txt")
                        hover_foreground Text(_("After Choices"), style="custom_btn_txt_hover")
                        action Preference("after choices", "toggle")

                    imagebutton:
                        auto "gui/button/radio_%s_background.png"
                        foreground Text(_("Transitions"), style="custom_btn_txt")
                        hover_foreground Text(_("Transitions"), style="custom_btn_txt_hover")
                        action InvertSelected(Preference("transitions", "toggle"))
                    # textbutton _("Unseen Text") action Preference("skip", "toggle")
                    # textbutton _("After Choices") action Preference("after choices", "toggle")
                    # textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                ## Additional vboxes of type "radio_pref" or "check_pref" can be
                ## added here, to add additional creator-defined preferences.
                vbox:
                    style_prefix "radio"
                    label _("Language")
                    imagebutton:
                        auto "gui/button/radio_%s_background.png"
                        foreground Text(_("Chinese"), style="custom_btn_txt")
                        hover_foreground Text(_("Chinese"), style="custom_btn_txt_hover")
                        action [SetVariable("config.language", "Chinese"), Language("Chinese"), Function(cllb_clear_font_cache)]

                    imagebutton:
                        auto "gui/button/radio_%s_background.png"
                        foreground Text(_("English"), style="custom_btn_txt")
                        hover_foreground Text(_("English"), style="custom_btn_txt_hover")
                        action [SetVariable("config.language", "English"), Language(None), Function(cllb_clear_font_cache)]

                    imagebutton:
                        auto "gui/button/radio_%s_background.png"
                        foreground Text(_("한국어"), style="custom_btn_txt")
                        hover_foreground Text(_("한국어"), style="custom_btn_txt_hover")
                        action [SetVariable("config.language", "Korean"), Language("Korean"), Function(cllb_clear_font_cache)]

                    null height 12
                    label _("Notifications")
                    imagebutton:
                        id "notifications_auto_close"
                        auto "gui/button/radio_%s_background.png"
                        foreground Text(_("Auto-close"), style="custom_btn_txt")
                        hover_foreground Text(_("Auto-close"), style="custom_btn_txt_hover")
                        action Function(notify_set_auto_close, True)
                        selected notify_auto_close_enabled()

                    imagebutton:
                        id "notifications_manual_close"
                        auto "gui/button/radio_%s_background.png"
                        foreground Text(_("Close manually"), style="custom_btn_txt")
                        hover_foreground Text(_("Close manually"), style="custom_btn_txt_hover")
                        action Function(notify_set_auto_close, False)
                        selected not notify_auto_close_enabled()

                    text _("Default duration: 3 seconds.") size 20 xmaximum 320

            null height (4 * gui.pref_spacing)

            hbox:
                yoffset -50
                style_prefix "slider"
                spacing 100
                box_wrap True

                vbox:
                    spacing 25
                    vbox:
                        label _("TEXT SPEED")
                        bar value Preference("text speed") style "bar"

                    vbox:
                        label _("AUTO-FORWARD TIME")
                        bar value Preference("auto-forward time") style "bar"

                    vbox:
                        label _("Dialogue Transparency")
                        bar value FieldValue(persistent, "dialogueBoxOpacity", range=1.0, style="bar") bar_invert True

                vbox:
                    spacing 25
                    if config.has_music:
                        vbox:
                            label _("MUSIC VOLUME")
                            hbox:
                                bar value Preference("music volume") style "bar"

                    if config.has_sound:

                        vbox:
                            label _("SOUND VOLUME")
                            hbox:
                                bar value Preference("sound volume") style "bar"

                                if config.sample_sound:
                                    textbutton _("Test") action Play("sound", config.sample_sound)


                    if config.has_voice:

                        vbox:
                            label _("VOICE VOLUME")
                            hbox:
                                bar id "dialogue_voice_volume" value Preference("voice volume") style "bar"

                                if config.sample_voice:
                                    textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:

                        imagebutton:
                            auto "gui/button/radio_%s_background.png"
                            foreground Text(_("Mute All"), style="custom_btn_txt")
                            hover_foreground Text(_("Mute All"), style="custom_btn_txt_hover")
                            action Preference("all mute", "toggle")

style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text

style slider_label_text:
    size 30

style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style custom_btn_txt:
    xoffset 65
    yoffset 9
    size 26

style custom_btn_txt_hover:
    xoffset 65
    yoffset 8
    color "#fff"
    size 26

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 5
    kerning 10

style pref_label_text:
    yalign 1.0
    # size 30

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing 10

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.button_text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.button_text_properties("check_button")

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.button_text_properties("slider_button")

style slider_vbox:
    xsize 400


## History screen ##############################################################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False

    use game_menu(_("History"), scroll=("viewport"), yinitial=1.0):
        
        style_prefix "history"

        for h in _history_list:

            window:
                # if "namebox_background" in h.who_args:
                
                ## This lays things out properly if history_height is None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Take the color of the who text from the Character, if
                        ## set.
                        # if "color" in h.who_args:
                        #     text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("The dialogue history is empty.")


## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    # xfill True
    xoffset -60
    ysize gui.history_height
    top_margin 40

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    text_align gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    text_align gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

# style history_label:
#     xfill True

# style history_label_text:
#     xalign 0.5


## Help screen #################################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            yoffset 20
            spacing 23

            hbox:
                
                spacing 20
                imagebutton:
                    auto "gui/button/help_tab_%s.png"
                    foreground Text(_("Keyboard"), style="confirm_txt_idle")
                    hover_foreground Text(_("Keyboard"), style="confirm_txt_hover")
                    selected_foreground Text(_("Keyboard"), style="confirm_txt_hover")
                    action SetScreenVariable("device", "keyboard")

                imagebutton:
                    auto "gui/button/help_tab_%s.png"
                    foreground Text(_("Mouse"), style="confirm_txt_idle")
                    hover_foreground Text(_("Mouse"), style="confirm_txt_hover")
                    selected_foreground Text(_("Mouse"), style="confirm_txt_hover")
                    action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Escape")
        text _("Accesses the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

    hbox:
        label "Shift+A"
        text _("Opens the accessibility menu.")
        
    hbox:
        label "M"
        text _("Mute all the sound.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

    hbox:
        label _("Mouse Wheel Up\nClick Rollback Side")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")


    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide")
        text _("Accesses the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.button_text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    text_align 1.0



################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    # System confirmations must stay above modal minigames and intercept input first.
    zorder 1000

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                # textbutton _("Yes") action yes_action
                imagebutton:
                    auto "gui/button/confirm_%s.png"
                    foreground Text(_("Yes"), style="confirm_txt_idle")
                    hover_foreground Text(_("Yes"), style="confirm_txt_hover")
                    action yes_action

                imagebutton:
                    auto "gui/button/confirm_%s.png"
                    foreground Text(_("No"), style="confirm_txt_idle")
                    hover_foreground Text(_("No"), style="confirm_txt_hover")
                    action no_action
                # textbutton _("No") action no_action

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_txt_idle:
    xalign 0.5
    yalign 0.5

style confirm_txt_hover:
    xalign 0.5
    yalign 0.5
    color "#fff"

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    text_align 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.button_text_properties("confirm_button")


## Skip indicator screen #######################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Skipping")

            text "▶" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▶" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▶" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is quicksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        hbox:
            spacing 8
            text "[message!tq]" xmaximum 760
            textbutton "×":
                id "native_notification_close"
                style "notification_close_button"
                action Hide("notify")
                tooltip _("Dismiss notification")
                alt _("Dismiss notification")

    if notify_auto_close_enabled():
        timer 3.0 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0.0
        yoffset -24
        easeout .30 alpha 1.0 yoffset 0
        easein .12 yoffset -8
        easeout .12 yoffset 0
        easein .10 yoffset -4
        easeout .10 yoffset 0
    on hide:
        easein .30 alpha 0.0 yoffset -8


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## NVL screen ##################################################################
##
## This screen is used for NVL-mode dialogue and menus.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Displays dialogue in either a vpgrid or the vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Displays the menu, if given. The menu may be displayed incorrectly if
        ## config.narrator_menu is set to True, as it is above.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## This controls the maximum number of NVL-mode entries that can be displayed at
## once.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    text_align gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    text_align gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    text_align gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.button_text_properties("nvl_button")



################################################################################
## Mobile Variants
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## Touch builds use the same sandbox icon stack as desktop so the in-game
## interface stays consistent across PC and Android.
screen quick_menu(coast6_override=False):
    variant "touch"

    zorder 100

    if quick_menu and not in_sandbox:
        hbox:
            style_prefix "quick"
            xalign 0.5
            yalign 1.0
            spacing 10

            imagebutton:
                auto "gui/button/quick_menu/history_%s.png"
                action ShowMenu('history')
                tooltip __("History")

            imagebutton:
                auto "gui/button/quick_menu/skip_%s.png"
                action Skip() alternate Skip(fast=True, confirm=True)
                tooltip __("Skip")

            imagebutton:
                auto "gui/button/quick_menu/auto_%s.png"
                action Preference("auto-forward", "toggle")
                tooltip __("Toggle Auto-Forward")

            imagebutton:
                auto "gui/button/quick_menu/save_%s.png"
                action ShowMenu('save')
                tooltip __("Save")

            imagebutton:
                auto "gui/button/quick_menu/load_%s.png"
                action ShowMenu('load')
                tooltip __("Load")

            imagebutton:
                auto "gui/button/quick_menu/qs_%s.png"
                action QuickSave()
                tooltip __("Quick Save")

            imagebutton:
                auto "gui/button/quick_menu/ql_%s.png"
                action QuickLoad()
                tooltip __("Quick Load")

            imagebutton:
                auto "gui/button/quick_menu/settings_%s.png"
                action [SetVariable("preferences_return_to_main_menu", False), ShowMenu('preferences')]
                tooltip __("Settings")
    elif in_sandbox and (quick_menu or coast6_override):
        $ _show_task_tracker = not coast6_override and tracked_task_panel_is_available()
        if _show_task_tracker:
            use tracked_task_panel()

        vbox:
            xalign 0.0
            yalign 0.3
            spacing 5

            if _show_task_tracker:
                use tracked_task_quick_button()

            imagebutton:
                auto "gui/button/quick_menu/history_%s.png"
                action ShowMenu('history')
                tooltip __("History")

            imagebutton:
                auto "gui/button/quick_menu/qs_%s.png"
                action QuickSave()
                tooltip __("Quick Save")

            imagebutton:
                auto "gui/button/quick_menu/ql_%s.png"
                action QuickLoad()
                tooltip __("Quick Load")

            imagebutton:
                auto "gui/button/quick_menu/auto_%s.png"
                action Preference("auto-forward", "toggle")
                tooltip __("Toggle Auto-Forward")

            imagebutton:
                auto "gui/button/quick_menu/skip_%s.png"
                action Skip() alternate Skip(fast=True, confirm=True)
                tooltip __("Skip")

            imagebutton:
                auto "gui/button/quick_menu/save_%s.png"
                action ShowMenu('save')
                tooltip __("Save")

            imagebutton:
                auto "gui/button/quick_menu/load_%s.png"
                action ShowMenu('load')
                tooltip __("Load")


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900
