#!/usr/bin/env python3
"""
🎄 Christmas Trivia Game with GUI 🎄
A festive trivia game with Santa asking questions about you!
"""

import tkinter as tk
from tkinter import messagebox, font
import random
from typing import List, Dict

class SantaTriviaGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Santa's Christmas Trivia")
        self.root.geometry("700x600")
        self.root.configure(bg="#1a472a")
        
        # Configure custom colors
        self.bg_color = "#1a472a"  # Dark green
        self.text_color = "#ffffff"  # White
        # Darker, richer Christmas red for buttons
        self.button_color = "#8B0000"  # Dark red
        self.button_hover = "#6e0000"  # Darker hover red
        
        self.current_question = 0
        self.score = 0
        self.clues_discovered = []
        
        # Riddle-style questions (free-text answers)
        self.questions = [
            {
                "question": "What has hands but cannot clap?",
                "answer": "clock",
                "clue": "69th and 3rd - this tells you where to look!"
            },
            {
                "question": "I'm full of keys but cannot open any door. What am I?",
                "answer": "piano",
                "clue": "Look where I would keep a Chopt salad!"
            },
            {
                "question": "I follow you everywhere during the day but disappear at night. What am I?",
                "answer": "shadow",
                "clue": "Look where I would keep the hot chocolate!"
            },
            {
                "question": "The more you take, the more you leave behind. What am I?",
                "answer": "footsteps",
                "clue": "Let's go to the intersection of a great new Rosalia song and a synonym for wide!"
            },
            {
                "question": "What gets wetter the more it dries?",
                "answer": "towel",
                "clue": "Look where I would keep our photo albums!"
            }
        ]
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the main UI"""
        # Title frame
        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(pady=20)
        
        title_font = font.Font(family="Helvetica", size=28, weight="bold")
        title_label = tk.Label(
            title_frame, 
            text="🎅 SANTA'S TRIVIA 🎅",
            font=title_font,
            bg=self.bg_color,
            fg="#FFD700"  # Gold
        )
        title_label.pack()
        
        subtitle_font = font.Font(family="Helvetica", size=12)
        subtitle_label = tk.Label(
            title_frame,
            text="Answer correctly to find your Christmas presents!",
            font=subtitle_font,
            bg=self.bg_color,
            fg=self.text_color
        )
        subtitle_label.pack()
        
        # Score frame
        score_frame = tk.Frame(self.root, bg=self.bg_color)
        score_frame.pack(pady=10)
        
        score_font = font.Font(family="Helvetica", size=14, weight="bold")
        self.score_label = tk.Label(
            score_frame,
            text=f"Score: {self.score}/{len(self.questions)}",
            font=score_font,
            bg=self.bg_color,
            fg="#00FF00"  # Green
        )
        self.score_label.pack()
        
        # Question frame
        self.question_frame = tk.Frame(self.root, bg=self.bg_color)
        self.question_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Santa display
        santa_font = font.Font(family="Helvetica", size=60)
        self.santa_label = tk.Label(
            self.question_frame,
            text="🎅",
            font=santa_font,
            bg=self.bg_color
        )
        self.santa_label.pack()
        
        # Question text
        question_font = font.Font(family="Helvetica", size=16, weight="bold")
        self.question_label = tk.Label(
            self.question_frame,
            text="",
            font=question_font,
            bg=self.bg_color,
            fg=self.text_color,
            wraplength=600,
            justify=tk.CENTER
        )
        self.question_label.pack(pady=20)
        
        # Answer input frame (free-text)
        self.answer_frame = tk.Frame(self.question_frame, bg=self.bg_color)
        self.answer_frame.pack(pady=10)

        input_font = font.Font(family="Helvetica", size=14)
        self.answer_entry = tk.Entry(
            self.answer_frame,
            font=input_font,
            width=40,
            justify=tk.CENTER
        )
        self.answer_entry.pack(pady=8)

        buttons_row = tk.Frame(self.answer_frame, bg=self.bg_color)
        buttons_row.pack(pady=6)

        submit_font = font.Font(family="Helvetica", size=12, weight="bold")
        # Use a Label as a custom button so bg color is consistent on macOS
        self.submit_btn = tk.Label(
            buttons_row,
            text="Submit",
            font=submit_font,
            bg=self.button_color,
            fg=self.text_color,
            width=12,
            height=1,
            bd=0,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.submit_btn.pack(side=tk.LEFT, padx=8)
        self.submit_btn.enabled = True
        def _on_submit_enter(e):
            if getattr(self.submit_btn, 'enabled', True):
                self.submit_btn.config(bg=self.button_hover)
        def _on_submit_leave(e):
            if getattr(self.submit_btn, 'enabled', True):
                self.submit_btn.config(bg=self.button_color)
        def _on_submit_click(e):
            if getattr(self.submit_btn, 'enabled', True):
                self.check_answer()
        self.submit_btn.bind('<Enter>', _on_submit_enter)
        self.submit_btn.bind('<Leave>', _on_submit_leave)
        self.submit_btn.bind('<Button-1>', _on_submit_click)

        self.hint_btn = tk.Label(
            buttons_row,
            text="Hint",
            font=submit_font,
            bg=self.button_color,
            fg=self.text_color,
            width=12,
            height=1,
            bd=0,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.hint_btn.pack(side=tk.LEFT, padx=8)
        def _on_hint_enter(e):
            self.hint_btn.config(bg=self.button_hover)
        def _on_hint_leave(e):
            self.hint_btn.config(bg=self.button_color)
        def _on_hint_click(e):
            self.show_hint()
        self.hint_btn.bind('<Enter>', _on_hint_enter)
        self.hint_btn.bind('<Leave>', _on_hint_leave)
        self.hint_btn.bind('<Button-1>', _on_hint_click)
        
        self.display_question()
    
    def display_question(self):
        """Display the current question"""
        if self.current_question >= len(self.questions):
            self.show_completion()
            return
        
        q_data = self.questions[self.current_question]
        self.question_label.config(text=q_data["question"])
        # Clear and focus the entry for free-text answer
        self.answer_entry.delete(0, tk.END)
        self.answer_entry.config(state=tk.NORMAL)
        self.submit_btn.config(state=tk.NORMAL)
        self.answer_entry.focus_set()
    
    def check_answer(self):
        """Check the free-text answer entered by the player"""
        q_data = self.questions[self.current_question]

        user_answer = self.answer_entry.get().strip().lower()

        # Temporarily disable input
        self.answer_entry.config(state=tk.DISABLED)
        self.submit_btn.config(state=tk.DISABLED)

        if user_answer == q_data["answer"].lower():
            # Correct answer
            self.score += 1
            self.clues_discovered.append(q_data["clue"])
            self.score_label.config(text=f"Score: {self.score}/{len(self.questions)}")

            messagebox.showinfo(
                "Correct",
                f"Great job!\n\n{q_data['clue']}"
            )

            self.current_question += 1
            self.root.after(1200, self.display_question)
        else:
            # Wrong answer - allow retry
            messagebox.showwarning(
                "Try Again",
                "Not quite right. Give it another try!"
            )
            # Re-enable input for retry
            self.answer_entry.delete(0, tk.END)
            self.answer_entry.config(state=tk.NORMAL)
            self.submit_btn.config(state=tk.NORMAL)
            self.answer_entry.focus_set()

    def show_hint(self):
        """Show a short non-spoiler hint for the current question."""
        if self.current_question >= len(self.questions):
            return
        q_data = self.questions[self.current_question]
        ans = q_data.get("answer", "")
        if not ans:
            messagebox.showinfo("Hint", "No hint available.")
            return
        # Provide a small hint: first letter and length
        first = ans[0].upper()
        length = len(ans)
        hint = f"Starts with '{first}' and is {length} letters long."
        messagebox.showinfo("Hint", hint)
    
    def show_completion(self):
        """Show the completion screen"""
        # Clear the question frame
        self.question_frame.destroy()
        
        completion_frame = tk.Frame(self.root, bg=self.bg_color)
        completion_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Completion message
        completion_font = font.Font(family="Helvetica", size=24, weight="bold")
        completion_label = tk.Label(
            completion_frame,
            text="🎄 GAME COMPLETE! 🎄",
            font=completion_font,
            bg=self.bg_color,
            fg="#FFD700"
        )
        completion_label.pack(pady=10)
        
        # Final score
        score_font = font.Font(family="Helvetica", size=18, weight="bold")
        final_score_label = tk.Label(
            completion_frame,
            text=f"Final Score: {self.score}/{len(self.questions)}",
            font=score_font,
            bg=self.bg_color,
            fg="#00FF00"
        )
        final_score_label.pack(pady=10)
        
        # Clues text
        clues_font = font.Font(family="Helvetica", size=12)
        clues_label = tk.Label(
            completion_frame,
            text="Your Present Clues:",
            font=clues_font,
            bg=self.bg_color,
            fg=self.text_color,
            weight="bold"
        )
        clues_label.pack(pady=10)
        
        # Clues list
        clues_text_frame = tk.Frame(completion_frame, bg="#0d2818", relief=tk.SUNKEN, bd=2)
        clues_text_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        clues_text = tk.Text(
            clues_text_frame,
            height=10,
            width=60,
            bg="#0d2818",
            fg="#00FF00",
            font=("Courier", 11),
            state=tk.DISABLED
        )
        clues_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        clues_text.config(state=tk.NORMAL)
        clues_content = "\n".join(self.clues_discovered)
        clues_text.insert(1.0, clues_content)
        clues_text.config(state=tk.DISABLED)
        
        # Merry Christmas message
        message_font = font.Font(family="Helvetica", size=14, weight="bold")
        message_label = tk.Label(
            completion_frame,
            text="🎅 Merry Christmas! Your presents await! 🎁",
            font=message_font,
            bg=self.bg_color,
            fg="#FF00FF"  # Magenta
        )
        message_label.pack(pady=10)
        
        # Exit button
        exit_btn = tk.Button(
            completion_frame,
            text="Exit Game",
            font=("Helvetica", 12),
            bg=self.button_color,
            fg=self.text_color,
            command=self.root.quit,
            width=20,
            height=2
        )
        exit_btn.pack(pady=10)


def main():
    """Main entry point"""
    root = tk.Tk()
    game = SantaTriviaGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
