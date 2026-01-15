import pygame
import sys
from classes import *
from chatgpt import genans
import random

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("sounds/back_music.mp3")
pygame.mixer.music.set_volume(0.5) 
pygame.mixer.music.play(-1)
title_style = pygame.font.Font("fonts/Bangers-Regular.ttf", 60)
button_txt_style = pygame.font.Font("fonts/Bangers-Regular.ttf", 36)
body_txtstyle = pygame.font.Font("fonts/Bangers-Regular.ttf",40)
correct_sound = pygame.mixer.Sound("sounds/correct.wav")
wrong_sound = pygame.mixer.Sound("sounds/wrong.wav")
button_click_sound = pygame.mixer.Sound("sounds/click_botton.mp3")
countdown_sound = pygame.mixer.Sound("sounds/count.mp3")
hero1_sound = pygame.mixer.Sound("sounds/hero1.mp3")
hero1_sound.set_volume(0.5)
hero2_sound = pygame.mixer.Sound("sounds/hero2.mp3")
hero2_sound.set_volume(0.5)
hero3_sound = pygame.mixer.Sound("sounds/hero3.mp3")
hero3_sound.set_volume(1)

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Guess Their Answer")
clock = pygame.time.Clock()
countdown_sound = pygame.mixer.Sound("sounds/count.mp3")
transition = Transition()
last_current_stage = None
hint_text = button_txt_style.render("Type your answer and press ENTER", True, (50, 50, 50))
hint_pos = (640 - hint_text.get_width()//2, 550)
round_end_overlay = pygame.Surface((1280, 720), pygame.SRCALPHA)
round_end_overlay.fill((0, 0, 0, 150))

round_end_panel = pygame.Surface((800, 500), pygame.SRCALPHA)
round_end_panel.fill((255, 255, 255, 230))
pygame.draw.rect(round_end_panel, (30, 144, 255), (0, 0, 800, 500), 3, border_radius=15)

round_end_answers_bg = pygame.Surface((700, 200), pygame.SRCALPHA)
round_end_answers_bg.fill((240, 240, 240, 200))
pygame.draw.rect(round_end_answers_bg, (255, 165, 0), (0, 0, 700, 200), 2, border_radius=10)

hint_pos = (640 - hint_text.get_width()//2, 550)

hint_bg = pygame.Surface((500, 50), pygame.SRCALPHA)
hint_bg.fill((255, 255, 255, 180))
hint_rect = hint_bg.get_rect(center=(640, 550))

question_bg = pygame.Surface((1200, 150), pygame.SRCALPHA)
question_bg.fill((255, 255, 255, 200))
answer_input_place_bg = pygame.Surface((500, 60), pygame.SRCALPHA)
answer_input_place_bg.fill((255, 255, 255, 180))

overlay = pygame.Surface((1280, 720), pygame.SRCALPHA)
overlay.fill((0, 0, 0, 150))
panel = pygame.Surface((800, 500), pygame.SRCALPHA)
panel.fill((255, 255, 255, 230))
answers_bg = pygame.Surface((700, 200), pygame.SRCALPHA)
answers_bg.fill((240, 240, 240, 200))

pygame.draw.rect(answers_bg, (255, 165, 0), (0, 0, 700, 200), 2, border_radius=10)

background = Background("images/background.jpg")
start_button = Button("Start", (540, 300), (200, 80))
countdown = Countdown(countdown_sound)
answer_input_place = AnswerInputPlace()
ai = AIPlayer()
answer_checker = AnswerChecker()
scoreboard = ScoreBoard()
round_manager = RoundManager()
temp_window = None
temp_window2 = None
human_avatar = None
ai_avatar = Character("images/ai.png", (1080, 400), (200, 250))
audience = Audience()
round_end_pause_start_time = None
progress_bar = ProgressBar()

hero_index = None
current_stage = "start"
question_display = None
q_and_a = genans()
rp = ResultProcess(q_and_a)
qus = rp.get_questions()
ans = rp.get_answers()
scores = rp.get_scores()
round_update_score_flag=[0,0,0]
who_got_it=[[0,0,0,0,0,0],
            [0,0,0,0,0,0],
            [0,0,0,0,0,0]]
current_question_index = 0
AI_start_time = None

continue_button = Button("Tap to Continue", (500, 500), (280, 80))
restart_button = EnhancedButton("PLAY AGAIN", (440, 450), (200, 80))
quit_button = EnhancedButton("QUIT", (640, 450), (200, 80))
easy_button = EnhancedButton("EASY", (540, 300), (200, 80))
moderate_button = EnhancedButton("MODERATE", (540, 400), (200, 80))
hard_button = EnhancedButton("HARD", (540, 500), (200, 80))
hero1_botton = HeroButton("images/hero1.png",(340, 320), (120,200), (220, 20, 60))
hero2_botton = HeroButton("images/hero2.png",(640, 320), (200,200), (220, 20, 60))
hero3_botton = HeroButton("images/hero3.png",(940, 320), (150,200), (220, 20, 60))
confirm_button = EnhancedButton("CONFIRM", (640, 620), (200, 80))
selected_hero = None

difficulty = None
AI_think_time_range = None
AI_answer_strategy = None

running = True
while running:
    current_current_stage = current_stage
    if last_current_stage != current_current_stage:
        transition.start(fade_in=False)
    last_current_stage = current_current_stage
    
    screen.fill((255, 255, 255))
    background.draw(screen)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEMOTION:
            if current_stage == "start":
                start_button.is_hovered = start_button.rect.collidepoint(event.pos)
            elif current_stage == "hero_select":
                hero1_botton.is_not_hoverd = not hero1_botton.rect.collidepoint(event.pos)
                hero2_botton.is_not_hoverd = not hero2_botton.rect.collidepoint(event.pos)
                hero3_botton.is_not_hoverd = not hero3_botton.rect.collidepoint(event.pos)
                confirm_button.is_hovered = confirm_button.rect.collidepoint(event.pos)
            elif current_stage == "difficulty_select":
                easy_button.is_hovered = easy_button.rect.collidepoint(event.pos)
                moderate_button.is_hovered = moderate_button.rect.collidepoint(event.pos)
                hard_button.is_hovered = hard_button.rect.collidepoint(event.pos)
            elif current_stage == "round_end":
                continue_button.is_hovered = continue_button.rect.collidepoint(event.pos)
            elif current_stage == "game_over":
                restart_button.is_hovered = restart_button.rect.collidepoint(event.pos)
                quit_button.is_hovered = quit_button.rect.collidepoint(event.pos)
    
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if current_stage == "start" and start_button.rect.collidepoint(event.pos):
                button_click_sound.play()
                current_stage = "hero_select"

            elif current_stage == "hero_select":
                if hero1_botton.rect.collidepoint(event.pos):
                    button_click_sound.play()
                    hero1_sound.play()
                    selected_hero = 1
                elif hero2_botton.rect.collidepoint(event.pos):
                    button_click_sound.play()
                    hero2_sound.play()
                    selected_hero = 2
                elif hero3_botton.rect.collidepoint(event.pos):
                    button_click_sound.play()
                    hero3_sound.play()
                    selected_hero = 3
                elif confirm_button.rect.collidepoint(event.pos) and selected_hero is not None:
                    button_click_sound.play()
                    hero_index = selected_hero
                    current_stage = "difficulty_select"
                    if hero_index == 1:
                        human_avatar = Character("images/hero1.png", (50, 400), (150, 200))
                    elif hero_index == 2:
                        human_avatar = Character("images/hero2.png", (40, 400), (200, 200))
                    else:
                        human_avatar = Character("images/hero3.png", (50, 400), (150, 200))

            elif current_stage == "difficulty_select":
                if easy_button.rect.collidepoint(event.pos):
                    button_click_sound.play()
                    difficulty = "easy"
                    AI_think_time_range = (7000, 9000)  
                    current_stage = "countdown"
                    countdown.start()
                elif moderate_button.rect.collidepoint(event.pos):
                    button_click_sound.play()
                    difficulty = "moderate"
                    AI_think_time_range = (5000, 7000)
                    current_stage = "countdown"
                    countdown.start()
                elif hard_button.rect.collidepoint(event.pos):
                    button_click_sound.play()
                    difficulty = "hard"
                    AI_think_time_range = (3000, 5000)
                    current_stage = "countdown"
                    countdown.start()
            elif current_stage == "round_end" and continue_button.rect.collidepoint(event.pos):
                button_click_sound.play()
                if round_manager.is_game_over():
                    current_stage = "game_over"
                else:
                    round_manager.new_round()
                    current_question_index += 1
                    answer_checker = AnswerChecker()
                    scoreboard = ScoreBoard()
                    temp_window = None
                    countdown = Countdown(countdown_sound)
                    answer_input_place = AnswerInputPlace()
                    current_stage = "countdown"
                    countdown.start()

            elif current_stage == "game_over":
                if restart_button.rect.collidepoint(event.pos):
                    button_click_sound.play()
                    current_question_index = 0
                    q_and_a = genans()
                    rp = ResultProcess(q_and_a)
                    qus = rp.get_questions()
                    ans = rp.get_answers()
                    scores = rp.get_scores()
                    answer_checker = AnswerChecker()
                    scoreboard = ScoreBoard()
                    round_manager = RoundManager()
                    temp_window = None
                    countdown = Countdown(countdown_sound)
                    answer_input_place = AnswerInputPlace()
                    round_update_score_flag = [0, 0, 0]
                    who_got_it = [[0,0,0,0,0,0], [0,0,0,0,0,0], [0,0,0,0,0,0]]
                    audience.reset()
                    progress_bar.reset()
                    AI_start_time = None
                    round_end_pause_start_time = None
                    current_stage = "start"
                
                elif 'quit_button' in locals() and quit_button.rect.collidepoint(event.pos):
                    button_click_sound.play()
                    running = False

        
        if current_stage == "input":
            screen.blit(hint_bg, hint_rect)
            screen.blit(hint_text, (hint_rect.centerx - hint_text.get_width()//2, 
                           hint_rect.centery - hint_text.get_height()//2))

            result = answer_input_place.handle_event(event)
            if result is not None:
                user_answer = result
                result = answer_checker.check(user_answer, ans[current_question_index])
                temp_window = TempWindow(result, "human")
                if result == "Right":
                    correct_sound.play()
                    for idx, valid_answer in enumerate(ans[current_question_index]):
                        if answer_checker._is_match(user_answer, valid_answer):
                            who_got_it[current_question_index][idx] = 1
                            score = scores[current_question_index][idx]
                            audience.give_to_human(score)
                            temp_window.score = score
                            scoreboard.update_score(score,0)
                            answer_checker.given_answers.add(user_answer)
                            break
                else:
                    wrong_sound.play()

        if current_stage == "round_end":
            screen.blit(round_end_panel, (240, 110))
            
            title = title_style.render(f"ROUND {round_manager.round} RESULTS", True, (30, 144, 255))
            screen.blit(title, (640 - title.get_width()//2, 140))
            
            human_score = round_manager.human_score[-1] if round_manager.human_score else 0
            ai_score = round_manager.AI_score[-1] if round_manager.AI_score else 0
            score_text = body_txtstyle.render(f"YOU {human_score} - {ai_score} AI", True, (50, 50, 50))
            score_rect = score_text.get_rect(center=(640, 220))
            screen.blit(score_text, score_rect)
            
            screen.blit(round_end_answers_bg, (290, 280))

            top_answer = TopAnswer(ans[current_question_index], scores[current_question_index], who_got_it[current_question_index])
            top_answer.draw(screen)
            
            continue_button = Button("Tap to Continue", (500, 500), (280, 80))
            continue_button.draw(screen)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if continue_button.rect.collidepoint(event.pos):
                    button_click_sound.play()
                    if round_manager.is_game_over():
                        current_stage = "game_over"
                    else:
                        round_manager.new_round()
                        current_question_index += 1
                        answer_checker = AnswerChecker()
                        scoreboard = ScoreBoard()
                        temp_window = None
                        countdown = Countdown(countdown_sound)
                        answer_input_place = AnswerInputPlace()
                        current_stage = "countdown"
                        countdown.start()    

    if current_stage == "start":
        start_button.draw(screen)
    elif current_stage == "hero_select":
        title = title_style.render("SELECT YOUR HERO", True, (220, 20, 60))
        screen.blit(title, (640 - title.get_width()//2, 150))
        hero1_botton.draw(screen)
        hero2_botton.draw(screen)
        hero3_botton.draw(screen)
        confirm_button.draw(screen)
        if selected_hero is not None:
            confirm_text = button_txt_style.render("Hero Selected!", True, (50, 205, 50))
            screen.blit(confirm_text, (640 - confirm_text.get_width()//2, 580))
    elif current_stage == "difficulty_select":
        title = title_style.render("SELECT DIFFICULTY", True, (220, 20, 60))
        screen.blit(title, (640 - title.get_width()//2, 150))
        easy_button.draw(screen)
        moderate_button.draw(screen)
        hard_button.draw(screen)

    elif current_stage == "countdown":
        audience.reset()
        progress_bar.reset()
        countdown.draw(screen)
        if countdown.is_finished():
            current_stage = "input"
            question = qus[current_question_index]
            question_display = QuestionDisplay(question, duration=50)
    elif current_stage == "input":
        human_avatar.draw(screen)
        ai_avatar.draw(screen)
        audience.update()
        audience.draw(screen)
        progress_bar.update(scoreboard.human_score, scoreboard.ai_score)
        progress_bar.draw(screen)
        screen.blit(hint_bg, hint_rect)
        screen.blit(hint_text, (hint_rect.centerx - hint_text.get_width()//2, 
                           hint_rect.centery - hint_text.get_height()//2))

        if AI_start_time is None:
            AI_start_time = pygame.time.get_ticks()
            if difficulty == "easy":
                AI_ans_pool = sorted([(ans, score) for ans, score in zip(ans[current_question_index], scores[current_question_index])], 
                                   key=lambda x: x[1])
                AI_ans_pool = [ans for ans, _ in AI_ans_pool]
                random.shuffle(AI_ans_pool[:3])
            elif difficulty == "moderate":
                AI_ans_pool = ans[current_question_index].copy()
            else:
                AI_ans_pool = sorted([(ans, score) for ans, score in zip(ans[current_question_index], scores[current_question_index])], 
                                   key=lambda x: x[1], reverse=True)
                AI_ans_pool = [ans for ans, _ in AI_ans_pool]

        if (pygame.time.get_ticks() - AI_start_time) >= random.randint(*AI_think_time_range):
            AI_start_time = pygame.time.get_ticks()
            if len(AI_ans_pool) > 0:
                if difficulty == "easy":
                    AI_answer = random.choice(AI_ans_pool[:4])  
                elif difficulty == "moderate":
                    AI_answer = random.choice(AI_ans_pool)
                else:
                    AI_answer = AI_ans_pool[0]
                    AI_ans_pool.pop(0)
            else:
                AI_answer = "I have no more idea."

            result = answer_checker.check(AI_answer, ans[current_question_index])
            temp_window2 = TempWindow(result, "AI")
            if result == "Right":
                for idx, valid_answer in enumerate(ans[current_question_index]):
                    if answer_checker._is_match(AI_answer, valid_answer):
                        who_got_it[current_question_index][idx] = 2
                        score = scores[current_question_index][idx]
                        audience.give_to_ai(score)
                        temp_window2.score = score
                        scoreboard.update_score(0, score)
                        answer_checker.given_answers.add(AI_answer)
                        break
            
        
        question_display.draw(screen)
        scoreboard.draw(screen)
        answer_input_place.draw(screen)

        if temp_window:
            temp_window.draw(screen,user_answer + " " + str(temp_window.score))
        if temp_window2:
            temp_window2.draw(screen,AI_answer + " " + str(temp_window2.score))
            
        if question_display.is_time_up():
            current_stage = "round_end"
            AI_start_time = None
        elif len(answer_checker.given_answers)==6:
            if round_end_pause_start_time is None:
                round_end_pause_start_time = pygame.time.get_ticks()
            if (pygame.time.get_ticks() - round_end_pause_start_time) >= 5000:
                current_stage = "round_end"
                AI_start_time = None
                round_end_pause_start_time = None

    elif current_stage == "round_end":
        if round_update_score_flag[round_manager.round-1] == 0 :
            answer_checker.given_answers = set()
            round_manager.update_scores(scoreboard.human_score,scoreboard.ai_score)
            round_update_score_flag[round_manager.round-1] = 1
        screen.blit(round_end_panel, (240, 110))
            
        title = title_style.render(f"ROUND {round_manager.round} RESULTS", True, (30, 144, 255))
        screen.blit(title, (640 - title.get_width()//2, 140))
        
        human_score = round_manager.human_score[-1] if round_manager.human_score else 0
        ai_score = round_manager.AI_score[-1] if round_manager.AI_score else 0
        score_text = body_txtstyle.render(f"YOU {human_score} - {ai_score} AI", True, (50, 50, 50))
        score_rect = score_text.get_rect(center=(640, 220))
        screen.blit(score_text, score_rect)
        
        screen.blit(round_end_answers_bg, (290, 280))
        
        continue_button = Button("Tap to Continue", (500, 500), (280, 80))
        continue_button.draw(screen)
        top_answer = TopAnswer(ans[current_question_index], scores[current_question_index], who_got_it[current_question_index])
        top_answer.draw(screen)

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if continue_button.rect.collidepoint(event.pos):
                button_click_sound.play()
                if round_manager.is_game_over():
                    current_stage = "game_over"
                else:
                    round_manager.new_round()
                    current_question_index += 1
                    answer_checker = AnswerChecker()
                    scoreboard = ScoreBoard()
                    temp_window = None
                    countdown = Countdown(countdown_sound)
                    answer_input_place = AnswerInputPlace()
                    current_stage = "countdown"
                    countdown.start()

    elif current_stage == "game_over":
        overlay = pygame.Surface((1280, 720), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        panel = pygame.Surface((900, 500), pygame.SRCALPHA)
        panel.fill((255, 255, 255, 240))
        pygame.draw.rect(panel, (30, 144, 255), (0, 0, 900, 500), 5, border_radius=20)
        screen.blit(panel, (190, 110))
        
        title = title_style.render("GAME OVER", True, (30, 144, 255))
        screen.blit(title, (640 - title.get_width()//2, 150))
        
        human_total = sum(round_manager.human_score)
        ai_total = sum(round_manager.AI_score)

        if human_total > ai_total:
            result_color = (50, 205, 50)
            result_text = "VICTORY!"
        elif human_total == ai_total:
            result_color = (255, 165, 0)
            result_text = "DRAW!"
        else:
            result_color = (220, 20, 60)
            result_text = "DEFEAT!"
        
        result = title_style.render(result_text, True, result_color)
        screen.blit(result, (640 - result.get_width()//2, 250))
        
        score = body_txtstyle.render(f"FINAL SCORE: {human_total} - {ai_total}", True, (50, 50, 50))
        screen.blit(score, (640 - score.get_width()//2, 350))
        
        pygame.draw.line(screen, (30, 144, 255), (340, 400), (940, 400), 3)
        
        restart_button = EnhancedButton("PLAY AGAIN", (440, 450), (200, 80))
        quit_button = EnhancedButton("QUIT", (640, 450), (200, 80))
        
        restart_button.draw(screen)
        quit_button.draw(screen)

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if restart_button.rect.collidepoint(event.pos):
                button_click_sound.play()
                current_question_index = 0
                q_and_a = genans()
                rp = ResultProcess(q_and_a)
                qus = rp.get_questions()
                ans = rp.get_answers()
                scores = rp.get_scores()
                answer_checker = AnswerChecker()
                scoreboard = ScoreBoard()
                round_manager = RoundManager()
                temp_window = None
                countdown = Countdown(countdown_sound)
                answer_input_place = AnswerInputPlace()
                round_update_score_flag = [0, 0, 0]
                who_got_it = [[0,0,0,0,0,0], [0,0,0,0,0,0], [0,0,0,0,0,0]]
                audience.reset()
                progress_bar.reset()
                AI_start_time = None
                round_end_pause_start_time = None
                current_stage = "start"
            elif quit_button.rect.collidepoint(event.pos):
                button_click_sound.play()
                running = False
    
    transition.update()
    transition.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.mixer.music.stop()
pygame.quit()
sys.exit()