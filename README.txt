Class diagram
+-------------------+       +-------------------+       +-------------------+
|      Button       |       |  EnhancedButton   |       |    HeroButton     |
+-------------------+       +-------------------+       +-------------------+
| - rect: Rect      |<>-----| - original_rect   |<>-----| - image: Surface  |
| - color: tuple    |       | - animation_speed |       | - rect: Rect      |
| - hover_color     |       | - current_scale   |       | - border_color    |
| - text: str       |       +-------------------+       | - border_width    |
| - font: Font      |       | + update()        |       | - is_not_hovered  |
| - is_hovered: bool|       | + draw()          |       +-------------------+
| - rounded: bool   |       +-------------------+       |  + draw()         |
| - shadow_offset   |                                   |  + is_clicked()   |
| - shadow_color    |                                   +-------------------+
+-------------------+ 
| + is_clicked()    |
| + draw()          |
+-------------------+
        ^
        |
+-------------------+       +------------------------+       +----------------+
|     Transition    |       |    AnswerInputPlace    |       | QuestionDisplay|
+-------------------+       +------------------------+       +----------------+
| - alpha: int      |       | -text: str             |       | -question: str |
| - speed: int      |       | -font: Font            |       | -duration: int |
| - active: bool    |       | -rect: Rect            |       | -start_time    |
| - fade_in: bool   |       | -active: Bool          |       | -font: Font    |
| - surface: Surface|       | -color_active: tuple   |       +----------------+
| - callback: func  |       | -color_inactive: tuple |       | + draw()       |
| - callback_trigger|       | -color                 |       | + is_time_up() |
+-------------------+       | -rect: Rect            |       +----------------+
| + start()         |       | -txt_surface           |       
| + update()        |       +------------------------+       
| + draw()          |       | + handle_event()       |
+-------------------+       | + draw()               |
                            | + get_text()           |
                            +------------------------+
        ^                              ^
        |                              |
+---------------------+       +---------------------------+            +---------------------+
|     Game (main)     |       |      AnswerChecker        |            |     ScoreBoard      |
+---------------------+       +---------------------------+            +---------------------+
| -current_stage: str |       | -given_answers            |            | -font: Font         |
| -clock: Clock       |       +---------------------------+            | -ai_score: int      |
+---------------------+       | + _normalize_text()       |            | -human_score: int   |
                              | + _split_by_connectors()  |            | -bg: Surface        |
                              | + _is_gerund_match()      |            +---------------------+
                              | + _is_article_match()     |            | + update_score()    |
                              | + _is_pronoun_match()     |            | + draw()            |
                              | + _is_plural_match()      |            +---------------------+
                              | + _is_preposition_match() |                     ^
                              | + _is_match()             |                     |
                              | + check()                 |                     |
                              +---------------------------+                     |
        ^                            ^                                          |
        |                            |                                          |
        |                            |                                          |
+------------------+           +---------------------+                 +----------------+
|   RoundManager   |           |      AIPlayer       |                 |   TempWindow   |
+------------------+           +---------------------+                 +----------------+
| -round: int      |           | -start_time         |                 | -result: str   |
| -max_rounds:int  |           +---------------------+                 | -font: Font    |
| -human_score:list|           | + generate_answer() |                 | -font2: Font   |
| -AI_score:list   |           +---------------------+                 | -start_time.   |
+------------------+                                                   | -player: str   |
| + update_scores()|                                                   | -score:int     |
| + new_round()    |                                                   +----------------+
| + is_game_over() |                                                   | + draw()       |
| + draw_summary() |                                                   +----------------+
+------------------+                                                          ^
        ^                                                                     |
        |                                                                     |
        |                                                                     |
+-------------------+       +----------------------+                 +------------------+
|   ResultProcess   |       |   Countdown          |                 |     TopAnswer    |
+-------------------+       +----------------------+                 +------------------+
| - raw_text: str   |       | -start_time          |                 | -ans: list       |
| - questions: list |       | -font: Font          |                 | -score: list     |
| - answers: list   |       | -start_time: Bool    |                 | -font: Font      |
| - scores: list    |       | -last_number: int    |                 | -who_got_it: str |
+-------------------+       | -countdown_sound.    |                 +------------------+
| + _parse()        |       | -sound_played: Bool  |                 | + draw()         |
| + get_questions() |       +----------------------+                 +------------------+
| + get_answers()   |       | + start()            |                        ^
| + get_scores()    |       | + draw()             |                        |
+-------------------+       | + is_finished()      |                        |
        ^                   +----------------------+                        |
        |                           ^                                       |
        |                           |                                       |
+-------------------+       +------------------------+       +---------------------+
|    Background     |       |         Audience       |<>-----|    AudienceMember   |
+-------------------+       +------------------------+       +---------------------+
| - image: Surface  |       | -members: list         |       | -position           |
+-------------------+       | -human_used_slots: int |       | -target_position    |
| + draw()          |       | -ai_used_slots: int    |       | -speed: int         |
+-------------------+       | -image                 |       | -owner: str         |
                            | -screen_width: int     |       | -moving: Bool       |
                            | -screen_height: int    |       | -image              |
                            | -grid_cols: int        |       +---------------------+                                                                                                                                                                                                                
                            | -grid_rows: int        |       | + move_to()         |
                            | -spacing_x: int        |       | + update()          |
                            | -spacing_y: int        |       | + draw()            |
                            | -center_start_x: int   |       +---------------------+
                            | -center_start_y: int   |                 ^
                            | -human_start_x: int    |                 |
                            | -human_start_y: int    |                 |
                            +------------------------+                 |
                            | + update()             |                 |
                            | + draw()               |                 |
                            | + _get_grid_position() |                 |
                            | + give_to_human()      |                 |
                            | + give_to_ai()         |                 |
                            | + reset()              |                 |
                            +------------------------+                 |
                                ^                                      |
                                |                                      |
                                |                                      |
                        +-----------------+       +------------------------------+
                        |    Character    |       |          ProgressBar         |
                        +-----------------+       +------------------------------+
                        | -image: Surface |       | -x: int                      |
                        | -position: tuple|       | -y:int                       |
                        | -size: tuple    |       | -width: int                  |
                        +-----------------+       | -height: int                 |
                        | + draw()        |       | -human_score: int            |
                        +-----------------+       | -ai_score: int               |
                                ^                 | -target_human_score: int     |
                                |                 | -target_ai_score: int        |
                                |                 | -max_score: int              |
                                |                 | -border_color: tuple         |
                                |                 | -human_color: tuple          |
                                |                 | -ai_color: tuple             |
                                |                 | -bg_color: tuple             |
                                |                 | -speed: float                |
                                |                 +------------------------------+
                                |                 | + update()                   |
                                |                 | + reset()                    |
                                |                 | + smooth_update()            |
                                |                 | + draw()                     |
                                |                 +------------------------------+
                +-------------------------------+
                |                               |
        +----------------+              +----------------+
        | HumanAvatar    |              | AIAvatar       |
        +----------------+              +----------------+
        | (hero1.png)    |              | (ai.png)       |
        | (hero2.png)    |              +----------------+
        | (hero3.png)    |
        +----------------+

Aknoledgement

Sounds
wrong.wav https://mixkit.co/free-sound-effects/wrong/
correct.mp3 https://sc.chinaz.com/yinxiao/240817013861.htm
count.mp3 https://www.aigei.com/item/321_kai_shi_d_1.html
click_button.mp3 https://www.aigei.com/item/button32.html
back_music.mp3 https://www.aigei.com/item/florallife.html
hero1.mp3 https://www.myinstants.com/en/instant/tung-tung-sahur-29124/
hero2.mp3 https://www.myinstants.com/en/instant/tralalero-tra-la-la-8817/
hero3.mp3 https://www.myinstants.com/en/instant/capuccino-assasino-italian-brainrot-26431/

Images
ai.png https://pngtree.com/element/down?id=NTc2Njg4OA==&type=1&time=1745992826&token=OTAyMWM5N2QwOGRjMmFjMGIwMmM5MjAzMTJkOWU4NTQ=&t=0
audience.png https://getemoji.com
background.png https://www.vecteezy.com/vector-art/3303295-mountains-background-game
hero1.png https://open.spotify.com/album/4sgnVYPWQoUMRcBJRayW6u
hero2.png https://www.rolimons.com/item/129849044559971
hero3.png https://brainrot.fandom.com/wiki/Capuchino_Assassino

Fonts
Bangers-Regular.ttf https://fonts.google.com/specimen/Bangers
NotoEmoji-Regular.ttf https://fonts.google.com/noto/specimen/Noto+Emoji

Persons
We would like to express our deepest appreciation to Dr. LAM Kin Tin for clearing up our confusion patiently even in midnight.
Thanks also to our group members for everyone's efforts.
