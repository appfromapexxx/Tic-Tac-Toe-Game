"""
圈圈叉叉遊戲 (Tic-Tac-Toe)
使用 Python Tkinter 建立的經典雙人對戰遊戲
"""

import tkinter as tk
from tkinter import messagebox


class TicTacToeGame:
    """圈圈叉叉遊戲主類別"""

    # 顏色配置
    COLORS = {
        'bg': '#1a1a2e',           # 深色背景
        'button_bg': '#16213e',    # 按鈕背景
        'button_hover': '#0f3460', # 按鈕懸停
        'x_color': '#00d9ff',      # X 的顏色（青藍色）
        'o_color': '#ff6b6b',      # O 的顏色（珊瑚紅）
        'win_color': '#4ecca3',    # 獲勝高亮顏色
        'text': '#eaeaea',         # 文字顏色
    }

    # 所有勝利組合（索引對應九宮格位置）
    WIN_PATTERNS = [
        [0, 1, 2],  # 第一橫排
        [3, 4, 5],  # 第二橫排
        [6, 7, 8],  # 第三橫排
        [0, 3, 6],  # 第一直排
        [1, 4, 7],  # 第二直排
        [2, 5, 8],  # 第三直排
        [0, 4, 8],  # 左上到右下對角線
        [2, 4, 6],  # 右上到左下對角線
    ]

    def __init__(self):
        """初始化遊戲"""
        self.root = tk.Tk()
        self.root.title("圈圈叉叉")
        self.root.configure(bg=self.COLORS['bg'])
        self.root.resizable(False, False)

        # 遊戲狀態
        self.current_player = 'X'
        self.move_count = 0
        self.buttons = []
        self.scores = {'X': 0, 'O': 0}
        self.game_active = True

        # 建立介面
        self._create_menu()
        self._create_scoreboard()
        self._create_turn_indicator()
        self._create_board()

    def _create_menu(self):
        """建立選單"""
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)

        options_menu = tk.Menu(menu_bar, tearoff=False)
        menu_bar.add_cascade(label="選項", menu=options_menu)
        options_menu.add_command(label="重新開始", command=self.reset_game)
        options_menu.add_command(label="重置計分", command=self.reset_scores)
        options_menu.add_separator()
        options_menu.add_command(label="結束遊戲", command=self.root.quit)

    def _create_scoreboard(self):
        """建立計分板"""
        score_frame = tk.Frame(self.root, bg=self.COLORS['bg'])
        score_frame.grid(row=0, column=0, columnspan=3, pady=(15, 5))

        # X 計分
        x_label = tk.Label(
            score_frame,
            text="X",
            font=("Helvetica", 24, "bold"),
            fg=self.COLORS['x_color'],
            bg=self.COLORS['bg']
        )
        x_label.grid(row=0, column=0, padx=20)

        self.x_score_label = tk.Label(
            score_frame,
            text="0",
            font=("Helvetica", 20),
            fg=self.COLORS['text'],
            bg=self.COLORS['bg']
        )
        self.x_score_label.grid(row=1, column=0)

        # 分隔符號
        vs_label = tk.Label(
            score_frame,
            text=":",
            font=("Helvetica", 24, "bold"),
            fg=self.COLORS['text'],
            bg=self.COLORS['bg']
        )
        vs_label.grid(row=0, column=1, rowspan=2, padx=15)

        # O 計分
        o_label = tk.Label(
            score_frame,
            text="O",
            font=("Helvetica", 24, "bold"),
            fg=self.COLORS['o_color'],
            bg=self.COLORS['bg']
        )
        o_label.grid(row=0, column=2, padx=20)

        self.o_score_label = tk.Label(
            score_frame,
            text="0",
            font=("Helvetica", 20),
            fg=self.COLORS['text'],
            bg=self.COLORS['bg']
        )
        self.o_score_label.grid(row=1, column=2)

    def _create_turn_indicator(self):
        """建立回合指示器"""
        self.turn_label = tk.Label(
            self.root,
            text="輪到 X",
            font=("Helvetica", 16),
            fg=self.COLORS['x_color'],
            bg=self.COLORS['bg']
        )
        self.turn_label.grid(row=1, column=0, columnspan=3, pady=10)

    def _create_board(self):
        """建立遊戲棋盤"""
        board_frame = tk.Frame(self.root, bg=self.COLORS['bg'])
        board_frame.grid(row=2, column=0, columnspan=3, padx=20, pady=(5, 20))

        for i in range(9):
            row = i // 3
            col = i % 3

            btn = tk.Button(
                board_frame,
                text=" ",
                font=("Helvetica", 32, "bold"),
                height=2,
                width=4,
                bg=self.COLORS['button_bg'],
                fg=self.COLORS['text'],
                activebackground=self.COLORS['button_hover'],
                activeforeground=self.COLORS['text'],
                relief=tk.FLAT,
                cursor="hand2",
                command=lambda idx=i: self._on_button_click(idx)
            )
            btn.grid(row=row, column=col, padx=3, pady=3)

            # 滑鼠懸停效果
            btn.bind('<Enter>', lambda e, b=btn: self._on_hover(b, True))
            btn.bind('<Leave>', lambda e, b=btn: self._on_hover(b, False))

            self.buttons.append(btn)

    def _on_hover(self, button, entering):
        """處理按鈕懸停效果"""
        if button['text'] == " " and self.game_active:
            if entering:
                button.configure(bg=self.COLORS['button_hover'])
            else:
                button.configure(bg=self.COLORS['button_bg'])

    def _on_button_click(self, index):
        """處理按鈕點擊事件"""
        if not self.game_active:
            return

        button = self.buttons[index]

        if button['text'] != " ":
            messagebox.showinfo("提示", "這裡已經有棋子了！")
            return

        # 放置棋子
        button['text'] = self.current_player
        button['fg'] = self.COLORS['x_color'] if self.current_player == 'X' else self.COLORS['o_color']
        self.move_count += 1

        # 檢查勝負
        if self._check_winner():
            return

        # 檢查平手
        if self.move_count == 9:
            self.game_active = False
            self.turn_label.config(text="平手！", fg=self.COLORS['text'])
            messagebox.showinfo("遊戲結束", "平手！")
            return

        # 切換玩家
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        self._update_turn_indicator()

    def _check_winner(self):
        """檢查是否有玩家獲勝"""
        for pattern in self.WIN_PATTERNS:
            a, b, c = pattern
            if (self.buttons[a]['text'] == self.buttons[b]['text'] == self.buttons[c]['text'] != " "):
                # 有玩家獲勝
                winner = self.buttons[a]['text']
                self.game_active = False

                # 高亮顯示獲勝連線
                for idx in pattern:
                    self.buttons[idx].configure(bg=self.COLORS['win_color'])

                # 更新計分
                self.scores[winner] += 1
                self._update_scoreboard()

                # 顯示結果
                self.turn_label.config(
                    text=f"{winner} 獲勝！",
                    fg=self.COLORS['x_color'] if winner == 'X' else self.COLORS['o_color']
                )
                messagebox.showinfo("遊戲結束", f"{winner} 獲勝！")
                return True

        return False

    def _update_turn_indicator(self):
        """更新回合指示器"""
        color = self.COLORS['x_color'] if self.current_player == 'X' else self.COLORS['o_color']
        self.turn_label.config(text=f"輪到 {self.current_player}", fg=color)

    def _update_scoreboard(self):
        """更新計分板"""
        self.x_score_label.config(text=str(self.scores['X']))
        self.o_score_label.config(text=str(self.scores['O']))

    def reset_game(self):
        """重置遊戲（保留計分）"""
        self.current_player = 'X'
        self.move_count = 0
        self.game_active = True

        for btn in self.buttons:
            btn.config(
                text=" ",
                bg=self.COLORS['button_bg'],
                fg=self.COLORS['text'],
                state=tk.NORMAL
            )

        self._update_turn_indicator()

    def reset_scores(self):
        """重置計分"""
        self.scores = {'X': 0, 'O': 0}
        self._update_scoreboard()
        self.reset_game()

    def run(self):
        """執行遊戲主迴圈"""
        # 視窗置中
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'+{x}+{y}')

        self.root.mainloop()


if __name__ == "__main__":
    game = TicTacToeGame()
    game.run()