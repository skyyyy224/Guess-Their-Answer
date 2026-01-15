import pygame
import random
from difflib import SequenceMatcher

pygame.init()
pygame.font.init()
button_txt_style = pygame.font.Font("fonts/Bangers-Regular.ttf", 36)
title_style = pygame.font.Font("fonts/Bangers-Regular.ttf", 60)
body_txtstyle = pygame.font.Font("fonts/Bangers-Regular.ttf", 40)

class Transition:
    def __init__(self):
        self.alpha = 0
        self.speed = 10
        self.active = False
        self.fade_in = True
        self.transition_surface = pygame.Surface((1280, 720))
        self.callback = None
        self.callback_triggered = False

    def start(self, fade_in=True, callback=None):
        if not self.active:
            self.alpha = 0 if fade_in else 255
            self.active = True
            self.fade_in = fade_in
            self.callback = callback
            self.callback_triggered = False
            
    def update(self):
        if self.active:
            if self.fade_in:
                self.alpha += self.speed
                if self.alpha >= 255:
                    self.alpha = 255
                    self.active = False
                    if self.callback and not self.callback_triggered:
                        self.callback()
                        self.callback_triggered = True
            else:
                self.alpha -= self.speed
                if self.alpha <= 0:
                    self.alpha = 0
                    self.active = False
                    if self.callback and not self.callback_triggered:
                        self.callback()
                        self.callback_triggered = True

    def draw(self, screen):
        if self.active:
            self.transition_surface.fill((0, 0, 0))
            self.transition_surface.set_alpha(self.alpha)
            screen.blit(self.transition_surface, (0, 0))
    
class ResultProcess:
    def __init__(self, raw_text):
        self.raw_text = raw_text
        self.questions = []
        self.answers = []
        self.scores = []
        self._parse()

    def _parse(self):
        blocks = self.raw_text.strip().split('\n\n')
        for block in blocks:
            lines = block.strip().split('\n')
            question_line = lines[0].strip()
            self.questions.append(question_line[3:].strip())

            answers_list = []
            scores_list = []
            for line in lines[1:]:
                if ':' in line and '-' in line:
                    _, rest = line.split(':', 1)
                    answer, score = rest.rsplit('-', 1)
                    answers_list.append(answer.strip())
                    scores_list.append(int(score.strip()))
            self.answers.append(answers_list)
            self.scores.append(scores_list)

    def get_questions(self):
        return self.questions

    def get_answers(self):
        return self.answers

    def get_scores(self):
        return self.scores

class Background:
    def __init__(self, image_path):
        self.image = pygame.image.load(image_path).convert()

    def draw(self, surface):
        surface.blit(self.image, (0, 0))

class Button:
    def __init__(self, text, pos, size, font_size=36, rounded=True):
        self.rect = pygame.Rect(pos, size)
        self.color = (30, 144, 255)
        self.hover_color = (50, 160, 255)
        self.text = text
        self.font = pygame.font.SysFont("fonts/Bangers-Regular.ttf", font_size)
        self.is_hovered = False
        self.rounded = rounded
        self.shadow_offset = 3
        self.shadow_color = (0, 0, 0, 100)
        
    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.rect.collidepoint(event.pos)
        return False
    
    def draw(self, surface):
        if self.rounded:
            shadow_rect = pygame.Rect(
                self.rect.x + self.shadow_offset,
                self.rect.y + self.shadow_offset,
                self.rect.width,
                self.rect.height
            )
            pygame.draw.rect(surface, self.shadow_color, shadow_rect, border_radius=12)
        
        color = self.hover_color if self.is_hovered else self.color
        if self.rounded:
            pygame.draw.rect(surface, color, self.rect, border_radius=12)
        else:
            pygame.draw.rect(surface, color, self.rect)

        text_surf = self.font.render(self.text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
        
        border_color = (255, 255, 255) if self.is_hovered else (200, 200, 200)
        if self.rounded:
            pygame.draw.rect(surface, border_color, self.rect, 2, border_radius=12)
        else:
            pygame.draw.rect(surface, border_color, self.rect, 2)

class EnhancedButton(Button):
    def __init__(self, text, pos, size, font=button_txt_style, rounded=True):
        super().__init__(text, pos, size, font_size=36, rounded=rounded)
        self.original_rect = pygame.Rect(pos, size)
        self.animation_speed = 0.2
        self.current_scale = 1.0
        
    def update(self):
        target_scale = 1.05 if self.is_hovered else 1.0
        self.current_scale += (target_scale - self.current_scale) * self.animation_speed
        self.rect = self.original_rect.inflate(
            (self.current_scale-1)*self.original_rect.width, 
            (self.current_scale-1)*self.original_rect.height
        )
        self.rect.center = self.original_rect.center
        
    def draw(self, surface):
        self.update()
        
        if self.is_hovered:
            glow = pygame.Surface((self.rect.width+20, self.rect.height+20), pygame.SRCALPHA)
            pygame.draw.rect(glow, (*(30, 144, 255), 30), glow.get_rect(), border_radius=16)
            surface.blit(glow, (self.rect.x-10, self.rect.y-10))
        
        super().draw(surface)

class Countdown:
    def __init__(self, countdown_sound=None):
        self.font = pygame.font.SysFont("fonts/Bangers-Regular.ttf", 100)
        self.start_time = None
        self.last_number = 4 
        self.countdown_sound = countdown_sound
        self.sound_played = False 

    def start(self):
        self.start_time = pygame.time.get_ticks()
        self.last_number = 4
        self.sound_played = False 
        if self.countdown_sound is not None:
            self.countdown_sound.play()

    def draw(self, surface):
        if self.start_time is None:
            return

        elapsed = (pygame.time.get_ticks() - self.start_time) // 1000
        current_number = 3 - elapsed
        
        if current_number != self.last_number and 0 < current_number <= 3:
            if not self.sound_played:
                if self.countdown_sound is not None:
                    self.countdown_sound.play()
                self.sound_played = True
            self.last_number = current_number
        
        if current_number > 0:
            text = self.font.render(str(current_number), True, (255, 0, 0))
            rect = text.get_rect(center=(640, 360))
            surface.blit(text, rect)

    def is_finished(self):
        return self.start_time is not None and (pygame.time.get_ticks() - self.start_time) > 3000

class QuestionDisplay:
    def __init__(self, question, duration):
        self.question = question
        self.duration = duration
        self.start_time = pygame.time.get_ticks()
        self.font = pygame.font.Font("fonts/Bangers-Regular.ttf", 50)

    def draw(self, surface):
        text = self.font.render(self.question, True, (0, 0, 0))
        surface.blit(text, (80, 40))

        elapsed = (pygame.time.get_ticks() - self.start_time) // 1000
        time_left = max(0, self.duration - elapsed)
        timer_text = self.font.render(f"Time: {time_left}s", True, (255, 0, 0))
        surface.blit(timer_text, (50, 90))

    def is_time_up(self):
        return (pygame.time.get_ticks() - self.start_time) > self.duration * 1000

class AnswerInputPlace:
    def __init__(self):
        self.text = ''
        self.font = pygame.font.Font("fonts/Bangers-Regular.ttf", 40)
        self.rect = pygame.Rect(400, 600, 480, 50)
        self.active = False 
        self.color_active = (30, 144, 255)
        self.color_inactive = (50, 50, 50)
        self.color = self.color_inactive
        self.txt_surface = self.font.render(self.text, True, self.color)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)
            self.color = self.color_active if self.active else self.color_inactive
        
        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                text = self.text.strip()
                self.text = ''
                self.txt_surface = self.font.render(self.text, True, self.color)
                return text
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                self.text += event.unicode
            self.txt_surface = self.font.render(self.text, True, self.color)
        return None

    def draw(self, surface):
        pygame.draw.rect(surface, (255, 255, 255), self.rect)
        pygame.draw.rect(surface, self.color, self.rect, 2)
        surface.blit(self.txt_surface, (self.rect.x+5, self.rect.y+5))

    def get_text(self):
        text = self.text.strip()
        self.text = ''
        return text

class AIPlayer:
    def __init__(self):
        self.start_time = pygame.time.get_ticks()

    def generate_answer(self,ans):
        if (pygame.time.get_ticks() - self.start_time) == 1000:
            self.start_time = pygame.time.get_ticks()
            return random.choice(ans)

class AnswerChecker:
    def __init__(self):
        self.given_answers = set()

    def _normalize_text(self, text):
        return text.lower().strip()

    def _split_by_connectors(self, text):
        connectors = ['or', 'and']
        parts = []
        current = text
        
        for connector in connectors:
            if connector in current:
                split_parts = current.split(connector)
                parts.extend([part.strip() for part in split_parts])
                current = connector
            else:
                parts.append(current)
                break
                
        return [part for part in parts if part and part not in connectors]

    def _is_gerund_match(self, answer, valid_answer):
        def normalize_gerund(word):
            if word.endswith('ing'):
                base = word[:-3]
                if base + 'e' + 'ing' == word:
                    return base + 'e'
                if len(base) > 1 and base[-1] == base[-2]:
                    return base[:-1]
                return base
            return word

        def normalize_singular(word):
            if word.endswith('s'):
                return word[:-1]
            return word

        answer_base = normalize_gerund(normalize_singular(answer))
        valid_base = normalize_gerund(normalize_singular(valid_answer))

        if answer_base == valid_base:
            return True

        if answer.endswith('ing') and answer_base == valid_answer:
            return True
        if valid_answer.endswith('ing') and valid_base == answer:
            return True

        return False

    def _is_article_match(self, answer, valid_answer):
        articles = ['the', 'a', 'an']
        
        answer_words = answer.split()
        valid_words = valid_answer.split()
        
        answer_clean = ' '.join(w for w in answer_words if w not in articles)
        valid_clean = ' '.join(w for w in valid_words if w not in articles)
        
        return answer_clean == valid_clean

    def _is_pronoun_match(self, answer, valid_answer):
        pronouns = ['their', 'his', 'her', 'my', 'your', 'our', 'its']
        answer_words = answer.split()
        valid_words = valid_answer.split()
        
        answer_clean = ' '.join(w for w in answer_words if w not in pronouns)
        valid_clean = ' '.join(w for w in valid_words if w not in pronouns)
        
        return answer_clean == valid_clean

    def _is_plural_match(self, answer, valid_answer):
        if answer.endswith('ves') and valid_answer.endswith('f'):
            if answer[:-3] + 'f' == valid_answer:
                return True
        if valid_answer.endswith('ves') and answer.endswith('f'):
            if valid_answer[:-3] + 'f' == answer:
                return True

        if answer.endswith('es') and valid_answer.endswith('s'):
            if answer[:-2] == valid_answer[:-1]:
                return True
        if valid_answer.endswith('es') and answer.endswith('s'):
            if valid_answer[:-2] == answer[:-1]:
                return True

        if answer.endswith('s') and not valid_answer.endswith('s'):
            if answer[:-1] == valid_answer:
                return True
        if valid_answer.endswith('s') and not answer.endswith('s'):
            if valid_answer[:-1] == answer:
                return True

        return False

    def _is_preposition_match(self, answer, valid_answer):
        prepositions = ['at', 'to', 'for', 'in', 'on', 'with', 'by', 'about', 'of', 'from']
        
        answer_words = answer.split()
        valid_words = valid_answer.split()
        
        def remove_preposition(words):
            result = []
            i = 0
            while i < len(words):
                if words[i] in prepositions:
                    i += 2
                else:
                    result.append(words[i])
                    i += 1
            return ' '.join(result)
        
        answer_clean = remove_preposition(answer_words)
        valid_clean = remove_preposition(valid_words)
        
        return answer_clean == valid_clean

    def _is_match(self, answer, valid_answer):
        answer = self._normalize_text(answer)
        valid_answer = self._normalize_text(valid_answer)
        
        if answer == valid_answer:
            return True
            
        answer_parts = self._split_by_connectors(answer)
        valid_parts = self._split_by_connectors(valid_answer)
        
        for a_part in answer_parts:
            for v_part in valid_parts:
                if self._is_gerund_match(a_part, v_part):
                    return True
                if self._is_article_match(a_part, v_part):
                    return True
                if self._is_pronoun_match(a_part, v_part):
                    return True
                if self._is_plural_match(a_part, v_part):
                    return True
                if self._is_preposition_match(a_part, v_part):
                    return True
            
        return False

    def check(self, answer, valid_answers):
        answer = answer.strip()
        
        for given_answer in self.given_answers:
            if self._is_match(answer, given_answer):
                return "Already given"
                
        for valid_answer in valid_answers:
            if self._is_match(answer, valid_answer):
                self.given_answers.add(answer)
                return "Right"
                
        return "Wrong"

class ScoreBoard:
    def __init__(self):
        self.font = pygame.font.Font("fonts/Bangers-Regular.ttf", 42)
        self.human_score = 0
        self.ai_score = 0
        self.bg = pygame.Surface((300, 80), pygame.SRCALPHA)
        self.bg.fill((0, 0, 0, 100))

    def update_score(self, human_points, ai_ponits):
        self.human_score += human_points
        self.ai_score += ai_ponits

    def draw(self, surface):
        surface.blit(self.bg, (980, 20))
        
        score_text = self.font.render(f"{self.human_score} : {self.ai_score}", True, (240, 240, 240))
        text_rect = score_text.get_rect(center=self.bg.get_rect(center=(1130, 60)).center)
        surface.blit(score_text, text_rect)
        
        label_font = pygame.font.Font("fonts/Bangers-Regular.ttf", 24)
        human_label = label_font.render("YOU", True, (30, 144, 255))
        ai_label = label_font.render("AI", True, (220, 20, 60))
        surface.blit(human_label, (1030, 30))
        surface.blit(ai_label, (1220 - ai_label.get_width(), 30))

class TempWindow:
    def __init__(self, result, player):
        self.result = result
        self.font = pygame.font.SysFont("fonts/Bangers-Regular.ttf", 36)
        self.font2 = pygame.font.Font("Noto_emoji/NotoEmoji-Regular.ttf", 36)
        self.start_time = pygame.time.get_ticks()
        self.player = player
        self.score = 0

    def draw(self, surface, content):
        if (pygame.time.get_ticks() - self.start_time) < 1000:
            if self.result == "Right":
                color = (50, 205, 50)
                icon = "\u2705" 
            elif self.result == "Wrong":
                color = (220, 20, 60)
                icon = "\u274C"
            else:
                color = (255, 165, 0)
                icon = "\u2757"

            temp_window_bg = pygame.Surface((400, 80), pygame.SRCALPHA)
            temp_window_bg.fill((*color, 180))
            

            if self.player == "human":
                pos = (200, 300)
            else:
                pos = (1080, 300)
            

            surface.blit(temp_window_bg, (pos[0]-200, pos[1]-40))

            icon_surf = self.font2.render(icon, True, (255, 255, 255))
            surface.blit(icon_surf, (pos[0]-180, pos[1]-20))

            text = f"{content}" if self.result == "Right" else f"{self.result}: {content}"
            text_surf = self.font.render(text, True, (255, 255, 255))
            surface.blit(text_surf, (pos[0]-120, pos[1]-20))
            
            elapsed = pygame.time.get_ticks() - self.start_time
            if elapsed < 200:
                scale = elapsed / 200
                pygame.transform.scale(surface, (int(1280*scale), int(720*scale)))

class RoundManager:
    def __init__(self):
        self.round = 1
        self.max_rounds = 3
        self.human_score = []
        self.AI_score =[]

    def update_scores(self, human_score, AI_score):
        self.human_score.append(human_score)
        self.AI_score.append(AI_score)

    def new_round(self):
        self.round += 1

    def is_game_over(self):
        return self.round >= self.max_rounds

    def draw_summary(self, surface):
        font = pygame.font.SysFont("fonts/Bangers-Regular.ttf", 50)
        text = font.render(f"Round {self.round} finished!", True, (0, 0, 0))
        surface.blit(text, (500, 200))

        score_text = font.render(f"Score this round: {self.human_score[-1]}:{self.AI_score[-1]}", True, (0, 0, 128))
        surface.blit(score_text, (500, 300))

    #def draw_final_winner(self, surface):
    #    font = pygame.font.SysFont(None, 60)
    #    human_total = sum(self.human_score)
     #   AI_total = sum(self.AI_score)
      #  text = font.render(f"Final Score: {human_total}:{AI_total}", True, (0, 0, 0))
       # surface.blit(text, (500, 300))
        #if human_total > AI_total:
         #   compete_result = "You Win!"
        #elif human_total == AI_total:
         #   compete_result = "Draw!"
        #else:
         #   compete_result = "AI Wins!"
        #winner_text = font.render(compete_result, True, (0, 0, 0))
        #surface.blit(winner_text, (500, 400))

class TopAnswer:
    def __init__(self,ans,score,who_got_it):
        self.ans = ans
        self.score = score
        self.font = pygame.font.SysFont("fonts/Bangers-Regular.ttf", 30)
        self.who_got_it = who_got_it
        
    def draw(self, surface):
        panel_center_x = 640 
        panel_center_y = 380 

        total_height = len(self.ans) * 30
        
        start_y = panel_center_y - total_height // 2
        
        for i in range(len(self.ans)):
            if self.who_got_it[i] == 1:
                color = (0, 0, 255)
            elif self.who_got_it[i] == 2:
                color = (255, 0, 0) 
            else:
                color = (0, 0, 0) 

            text = self.font.render(f"{self.ans[i]}: {self.score[i]}", True, color)
            
    
            text_x = panel_center_x - text.get_width() // 2
            text_y = start_y + i * 30 
            
            surface.blit(text, (text_x, text_y))

class Character:
    def __init__(self, image_path, position, size=None):
        self.image = pygame.image.load(image_path).convert_alpha()
        if size:
            self.image = pygame.transform.scale(self.image, size)
        self.position = position

    def draw(self, screen):
        screen.blit(self.image, self.position)

class AudienceMember:
    def __init__(self, position, image):
        self.position = position
        self.target_position = position
        self.speed = 2
        self.owner = "center"
        self.moving = False
        self.image = image  

    def move_to(self, target_pos, new_owner):
        self.target_position = target_pos
        self.moving = True
        self.owner = new_owner

    def update(self):
        if self.moving:
            x, y = self.position
            tx, ty = self.target_position
            dx, dy = tx - x, ty - y
            dist = (dx**2 + dy**2) ** 0.5
            if dist > self.speed:
                x += self.speed * dx / dist
                y += self.speed * dy / dist
                self.position = (x, y)
            else:
                self.position = self.target_position
                self.moving = False
            self.position = (x, y)

    def draw(self, screen):
        img_rect = self.image.get_rect(center=(int(self.position[0]), int(self.position[1])))
        screen.blit(self.image, img_rect)


class Audience:
    def __init__(self, count=100):
        self.members = []
        self.human_used_slots = 0
        self.ai_used_slots = 0

        initial = pygame.image.load("images/audience.png").convert_alpha()
        self.image = pygame.transform.scale(initial, (30, 30))

        self.screen_width = 1280
        self.screen_height = 720
        self.grid_cols = 10
        self.grid_rows = 10
        self.spacing_x = 30
        self.spacing_y = 35

        total_width = self.grid_cols * self.spacing_x
        total_height = self.grid_rows * self.spacing_y

        self.center_start_x = (self.screen_width - total_width) // 2
        self.center_start_y = (self.screen_height - total_height) // 2
        self.human_start_x = 50
        self.human_start_y = self.center_start_y
        self.ai_start_x = self.screen_width - total_width - 50
        self.ai_start_y = self.center_start_y

        # 创建初始的100个观众成员在中间
        for i in range(count):
            row = i // self.grid_cols
            col = i % self.grid_cols
            x = self.center_start_x + col * self.spacing_x
            y = self.center_start_y + row * self.spacing_y
            member = AudienceMember((x, y), self.image)
            self.members.append(member)

    def update(self):
        for member in self.members:
            member.update()

    def draw(self, screen):
        for member in self.members:
            member.draw(screen)

    def _get_grid_position(self, index, side):
        row = index // self.grid_cols
        col = index % self.grid_cols

        if side == "human":
            x = self.human_start_x + col * self.spacing_x
            y = self.human_start_y + row * self.spacing_y
        elif side == "ai":
            x = self.ai_start_x + col * self.spacing_x
            y = self.ai_start_y + row * self.spacing_y
        else:
            raise ValueError("Invalid side")

        return (x, y)

    def give_to_human(self, amount):
        center_members = [m for m in self.members if m.owner == "center"]
        for i in range(amount):
            if i >= len(center_members):
                break
            member = center_members[i]
            slot = self.human_used_slots
            pos = self._get_grid_position(slot, "human")
            member.move_to(pos, "human")
            self.human_used_slots += 1

    def give_to_ai(self, amount):
        center_members = [m for m in self.members if m.owner == "center"]
        for i in range(amount):
            if i >= len(center_members):
                break
            member = center_members[i]
            slot = self.ai_used_slots
            pos = self._get_grid_position(slot, "ai")
            member.move_to(pos, "ai")
            self.ai_used_slots += 1

    def reset(self):
        for i, member in enumerate(self.members):
            row = i // self.grid_cols
            col = i % self.grid_cols
            x = self.center_start_x + col * self.spacing_x
            y = self.center_start_y + row * self.spacing_y
            member.position = (x, y)
            member.target_position = (x, y)
            member.owner = "center"
            member.moving = False

        self.human_used_slots = 0
        self.ai_used_slots = 0

class ProgressBar:
    def __init__(self, pos=(240, 100), size=(800, 20)):
        self.x, self.y = pos
        self.width, self.height = size
        self.human_score = 0
        self.ai_score = 0
        self.target_human_score = 0
        self.target_ai_score = 0
        self.max_score = 100
        self.border_color = (0, 0, 0)
        self.human_color = (0, 102, 204)
        self.ai_color = (204, 0, 0)
        self.bg_color = (220, 220, 220)
        self.speed = 1.0

    def update(self, human_score, ai_score):
        self.target_human_score = human_score
        self.target_ai_score = ai_score

    def reset(self):
        self.human_score = 0
        self.ai_score = 0
        self.target_human_score = 0
        self.target_ai_score = 0

    def smooth_update(self):
        if self.target_human_score != 0:
            if abs(self.human_score - self.target_human_score) > 0.5:
                if self.human_score < self.target_human_score:
                    self.human_score += self.speed
                else:
                    self.human_score -= self.speed
            else:
                self.human_score = self.target_human_score

        if self.target_ai_score != 0:
            if abs(self.ai_score - self.target_ai_score) > 0.5:
                if self.ai_score < self.target_ai_score:
                    self.ai_score += self.speed
                else:
                    self.ai_score -= self.speed
            else:
                self.ai_score = self.target_ai_score

    def draw(self, screen):
        self.smooth_update()
        
        bg_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, (240, 240, 240), bg_rect, border_radius=10)
        pygame.draw.rect(screen, (200, 200, 200), bg_rect, 2, border_radius=10)

        human_width = int(self.width * min(1.0, self.human_score / self.max_score))
        if human_width > 0:
            human_rect = pygame.Rect(self.x, self.y, human_width, self.height)
            pygame.draw.rect(screen, self.human_color, human_rect, border_radius=10)

        ai_width = int(self.width * min(1.0, self.ai_score / self.max_score))
        if ai_width > 0:
            ai_rect = pygame.Rect(self.x + self.width - ai_width, self.y, ai_width, self.height)
            pygame.draw.rect(screen, self.ai_color, ai_rect, border_radius=10)
        
        middle_x = self.x + self.width // 2
        pygame.draw.line(screen, (255, 255, 255), (middle_x, self.y-5), (middle_x, self.y + self.height+5), 3)
        
        if self.human_score > 0 or self.ai_score > 0:
            glow = pygame.Surface((self.width, self.height+10), pygame.SRCALPHA)
            pygame.draw.rect(glow, (255, 255, 255, 30), (0, 0, self.width, self.height+10), border_radius=10)
            screen.blit(glow, (self.x, self.y-5))

class HeroButton:
    def __init__(self, image_path, pos, size, border_color=None, border_width=3):
        initial_image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(initial_image, size)
        self.rect = self.image.get_rect(center=pos)
        self.border_color = border_color
        self.border_width = border_width
        self.is_not_hoverd = True

    def draw(self, surface):
        surface.blit(self.image, self.rect)
        if self.border_color and self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(
                surface,
                self.border_color,
                self.rect.inflate(self.border_width * 2, self.border_width * 2),  # 边框外扩
                self.border_width
            )

    def is_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)