#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""五子棋（Gomoku）— 使用 Python 标准库 tkinter 实现的桌面小游戏。

规则：
  - 15×15 棋盘，黑棋先行，双方轮流落子。
  - 横、竖、斜任意方向先连成五子者获胜。
  - 支持「悔棋」「重新开始」，界面下方显示当前轮到哪一方。

运行：python gomoku.py
"""

import tkinter as tk
from tkinter import messagebox

BOARD_SIZE = 15          # 15 路棋盘
CELL = 40                # 每格像素
MARGIN = 30              # 棋盘边距
STONE_R = 16             # 棋子半径
EMPTY, BLACK, WHITE = 0, 1, 2
COLOR = {BLACK: "#111111", WHITE: "#f5f5f5"}
TEXT = {BLACK: "黑棋", WHITE: "白棋"}


class Gomoku:
    def __init__(self, root):
        self.root = root
        self.root.title("五子棋 Gomoku")
        self.root.resizable(False, False)

        self.board = [[EMPTY] * BOARD_SIZE for _ in range(BOARD_SIZE)]
        self.history = []          # [(row, col, player)]
        self.current = BLACK       # 黑棋先行
        self.game_over = False

        size = MARGIN * 2 + CELL * (BOARD_SIZE - 1)
        self.canvas = tk.Canvar(
            root, width=size, height=size, bg="#dcb35c",
            highlightthickness=0, cursor="crosshair"
        )
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_click)

        bar = tk.Frame(root)
        bar.pack(fill=tk.X, padx=8, pady=8)
        self.status = tk.Label(bar, text="", font=("Microsoft YaHei", 12))
        self.status.pack(side=tk.LEFT)
        tk.Button(bar, text="悔棋", command=self.undo).pack(side=tk.RIGHT, padx=4)
        tk.Button(bar, text="重新开始", command=self.restart).pack(side=tk.RIGHT)

        self.draw_board()
        self.update_status()

    # ---------- 绘制 ----------
    def draw_board(self):
        self.canvas.delete("all")
        end = MARGIN + CELL * (BOARD_SIZE - 1)
        for i in range(BOARD_SIZE):
            p = MARGIN + CELL * i
            self.canvas.create_line(MARGIN, p, end, p, fill="#5a4626")
            self.canvas.create_line(p, MARGIN, p, end, fill="#5a4626")
        # 星位
        for r, c in [(3, 3), (3, 11), (11, 3), (11, 11), (7, 7)]:
            x, y = self.xy(r, c)
            self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill="#5a4626", outline="")
        # 已落子
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if self.board[r][c] != EMPTY:
                    self.draw_stone(r, c, self.board[r][c])

    def draw_stone(self, r, c, player):
        x, y = self.xy(r, c)
        self.canvas.create_oval(
            x - STONE_R, y - STONE_R, x + STONE_R, y + STONE_R,
            fill=COLOR[player], outline="#333333", width=1, tags="stone"
        )

    def xy(self, r, c):
        return MARGIN + CELL * c, MARGIN + CELL * r

    def update_status(self):
        if self.game_over:
            return
        self.status.config(text=f"轮到：{TEXT[self.current]}")

    # ---------- 交互 ----------
    def on_click(self, event):
        if self.game_over:
            return
        c = round((event.x - MARGIN) / CELL)
        r = round((event.y - MARGIN) / CELL)
        if not (0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE):
            return
        if self.board[r][c] != EMPTY:
            return
        # 点击需靠近交叉点
        x, y = self.xy(r, c)
        if abs(event.x - x) > CELL / 2 or abs(event.y - y) > CELL / 2:
            return

        self.board[r][c] = self.current
        self.history.append((r, c, self.current))
        self.draw_stone(r, c, self.current)

        if self.check_win(r, c, self.current):
            self.game_over = True
            self.status.config(text=f"{TEXT[self.current]} 获胜！")
            messagebox.showinfo("游戏结束", f"{TEXT[self.current]} 获胜！")
            return

        if len(self.history) == BOARD_SIZE * BOARD_SIZE:
            self.game_over = True
            self.status.config(text="平局！")
            messagebox.showinfo("游戏结束", "棋盘已满，平局！")
            return

        self.current = WHITE if self.current == BLACK else BLACK
        self.update_status()

    def check_win(self, r, c, player):
        for dr, dc in ((1, 0), (0, 1), (1, 1), (1, -1)):
            count = 1
            for sign in (1, -1):
                rr, cc = r + dr * sign, c + dc * sign
                while 0 <= rr < BOARD_SIZE and 0 <= cc < BOARD_SIZE and self.board[rr][cc] == player:
                    count += 1
                    rr += dr * sign
                    cc += dc * sign
            if count >= 5:
                return True
        return False

    def undo(self):
        if not self.history:
            return
        r, c, player = self.history.pop()
        self.board[r][c] = EMPTY
        self.current = player
        self.game_over = False
        self.draw_board()
        self.update_status()

    def restart(self):
        self.board = [[EMPTY] * BOARD_SIZE for _ in range(BOARD_SIZE)]
        self.history.clear()
        self.current = BLACK
        self.game_over = False
        self.draw_board()
        self.update_status()


def main():
    root = tk.Tk()
    Gomoku(root)
    root.mainloop()


if __name__ == "__main__":
    main()
