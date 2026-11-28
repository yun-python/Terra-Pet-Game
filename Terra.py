try:                                #Import     Ok
    from sys import argv
    import re
    from PyQt6.QtWidgets import (
        QApplication, QWidget, QPushButton, 
        QVBoxLayout, QHBoxLayout,
        QLabel, QDialog, 
        QTextEdit,QPlainTextEdit,QAbstractSpinBox,
        QLineEdit,QSpinBox,QScrollArea,QGridLayout,QFrame)
    from PyQt6.QtCore import (Qt,QEvent,QTimer,QPoint,
        QPropertyAnimation,QEasingCurve,QRect)
    from PyQt6.QtGui import QPixmap, QTextCursor
    from json import load,dump,JSONDecodeError
    from collections import Counter
    from time import gmtime
    from random import randint
    import pygame.mixer
    from pygame import error as mp3_error
    from openai import OpenAI,OpenAIError
    from datetime import date
    from pathlib import Path
    from math import sin, pi
    from array import array
    from webbrowser import open_new_tab
    import requests
    from packaging import version
except ImportError:                 #Import     Error
    print("Your environment may not be compatible <<Error>>")
    input("Enter any key to exit (｡•́︿•̀｡): ")
    exit()

class Cal:                          #Operation  Manager
    @staticmethod
    def buy(money, day, price):
        if money>=price:
            money=money-price
            day=day+0.5
            return money,day,True
        return money,day,False
    @staticmethod
    def work(money,day,work_money):
        money=money+work_money
        day=day+0.5
        return money,day
    @staticmethod
    def dict_text(dict_: dict = None):
        if dict_ is None:
            dict_ = {}
        text = ""
        try:
            for key, value in dict_.items():
                if value and key:
                    text += f"{key}*{value}."
        except (ValueError, AttributeError):
            pass
        if not text:
            text = "empty"
        return text
    @staticmethod
    def _is_empty(backpack: dict) -> bool:
        return not any(v > 0 for v in backpack.values())
    @staticmethod
    def list_text(list_use:list,per_line: int = 3):
        if not list_use:
            return "empty", None

        counter = Counter(list_use)
        items = [f"{item}*{count} ." for item, count in counter.items()]
        text = "\n".join(
            " ".join(items[i:i + per_line])
            for i in range(0, len(items), per_line)
        )
        return text, dict(counter)
class Translate:                    #Translate  Manager
    _COMMON = {
        "Rock": "石头",
        "Paper": "布",
        "Scissors": "剪刀",

        "Exit": "退出",
        "Play Card": "出牌",

        "Backpack": "背包",
        "HuntBackpack": "探险背包",
        "Money": "金钱",
        "money": "金钱",
        "empty": "空",
        "is": "是",

        "CHINESE": "中文",
        "ENGLISH": "英文",

        "AI Say": "AI说",
        "AI": "AI",

        "Time Zone": "时区",

        "Eclipse": "随光变",
        "Daybreak": "晨曦白",
        "Midnight": "子夜黑",
        "Azure": "晴空蓝",
        "Nebula": "星河紫",
        "Golden Hour": "暖阳橙",
        "Theme": "主题",

        "OK": "确定",
        "O-K": "确定",
        "Close": "关闭",

        "Yes": "是",
        "No": "否",
        "Next": "下一个",
        "Back": "返回",
        "Go": "走",

        "Buy": "购买",
        "Sell": "卖",
        "Sell All": "一键卖光",
        "Eat": "吃",

        "Street": "街道",
        "Settings": "设置",
        "Setting": "设置",
        "SET": "设置",
        "Set": "设置",

        "Announcement": "公告",
        "Log": "日志",
        "Error": "错误",
        "Game": "游戏",
        "Win": "胜利",
        "Over": "结束",

        "Hunt": "寻宝",
        "Shop": "商店",
        "Hunt-Shop": "冒险家商店",
        "Hunt Shop": "冒险家商店",

        "Day": "天数",
        "Name": "名字",
        "Pet": "宠物",
        "Emoji": "表情",
        "Hungry": "饥饿",
        "Favor": "感情",

        "Help": "帮助",
        "Info": "信息",
        "Date": "日期",
        "Su": "切换身份",
        "Password": "密码",
        "Hostname": "主机名",
        "Root-next": "永久root",

        "URL": "URL",
        "API-KEY": "API密钥",
        "MODEL": "模型",
        "NAME": "名称",
        "Pet-name": "宠物名",

        "Check for Updates": "检查更新",
        "Languages": "语言",
        "Languages:": "语言:",
        "LANGUAGES": "语言",

        "More": "更多",
        "Music": "音乐",
        "NUMBER": "数量",
        "Tag": "标签",
        "CH": "中文",
        "SeeMore": "查看更多",

        "AI Settings": "AI设置",
        "AI Setting": "AI设置",
        
        "Pass": "过",

    }

    _FOOD = {
        "apple": "苹果",
        "banana": "香蕉",
        "chicken": "鸡肉",
        "beef": "牛肉",
        "pork": "猪肉",
        "shrimp": "虾",
        "tofu": "豆腐",
        "noodle": "面条",
        "pasta": "意大利面",
        "cheese": "奶酪",
        "yogurt": "酸奶",
        "butter": "黄油",
        "jam": "果酱",
        "honey": "蜂蜜",
        "oat": "燕麦",
        "barley": "大麦",
        "quinoa": "藜麦",
        "lentil": "扁豆",
        "pea": "豌豆",
        "carrot": "胡萝卜",
        "potato": "土豆",
        "tomato": "番茄",
        "onion": "洋葱",
        "garlic": "大蒜",
        "ginger": "姜",
    }

    _HUNT = {
        "broken_light": "破灯",
        "broken_car": "破车",
        "broken_phone": "破手机",
        "broken_computer": "破电脑",
        "broken_tv": "破电视",
        "broken_furniture": "破家具",
    }

    DICT_GUI = {
        "Expand All": "全部展开",
        "Collapse All": "全部折叠",
        "Reset": "重置",
        "View Log": "日志查看",
        "AI Memory Management": "AI记忆管理",
        "Show/Hide Pet": "显示/隐藏宠物",
        "Music Settings": "音乐设置",
        "Terminal": "终端",
        "Visit Github": "访问仓库",

        "Turn left": "向左",
        "Forward": "向前",
        "Turn right": "向右",

        "Number Bomb": "数字炸弹",
        "Single Card": "单张卡牌",
        "Rock-Paper-Scissors": "猜拳",
        "AI Chat": "AI聊天",
        "Treasure Hunt": "寻宝",

        "MP3": "外部MP3",
        "Random Music": "随机音频",
        "None": "不用",
        **_COMMON,
        **_FOOD,
        **_HUNT,
    }

    DICT_TEXT = {
        "Found":"找到",
        "keep":"保留",
        "check for update":"检查更新",
        "Passing by a shop menu:": "路过一家店 菜单:",
        "Image not found.":"图片错误",
        "using text instead.":"宠物已经使用文字代替",
        "Please add pet.png to the file_date folder. ":"请在file_date文件夹中添加pet.png文件",
        "Audio file not found.":"音频模式" ,
        "Silent mode enabled.":"正在使用无声模式" ,
        "Please add music.mp3 to the file_date folder.":"请在file_date文件夹中添加music.mp3文件",
        "Stay?": "留下？",
        "Buy quantity:": "购买个数:",
        "Eat quantity": "食用个数",
        "Eat:": "食用:",
        "Sorry":"抱歉",
        "Money not enough": "金钱不足",
        "Backpack is empty": "背包空空如也",
        "Name?": "名字?",
        "PetName?": "宠物名?",
        "Hello": "你好",
        "Anything fun today?": "今天有什么好玩的吗?",
        "Reset!": "确定重置?",
        "Reset complete": "已重置",
        "Welcome": "欢迎",
        "Enjoy": "使用愉快",
        "Use?": "使用?",
        "Visit Github?": "访问Github?",
        "Chat": "聊天",
        "AI is not configured yet": "AI尚未配置成功",
        "Network request failed": "网络请求失败",
        "You Play:": "你出:",
        "AI Rock-Paper-Scissors": "AI猜拳",
        "You win": "你赢了",
        "AI win": "AI赢了",
        "It is a draw": "平局",
        "Got ": "得到 ",
        "Lost ": "失去 ",
        "Bomb": "炸弹",
        "Bomb is ": "炸弹是 ",
        "Card Game": "卡牌对战",
        "AI Pet": "AI宠物",
        "Go:": "方向:",
        "Del": "删除",

        "Buy:": "购买:",
        "Shop:": "商店:",
        "Price:": "价格:",
        "New version available:": "发现新版本:",
        "Your version:": "当前版本：",
        "Current version:": "当前版本：",
        "You are up to date.": "已是最新版本->",
        "Open GitHub to download ?": "打开 GitHub 下载?",
        **_COMMON,
        **_FOOD,
        **_HUNT,


    }

    DICT_TEXT_CONVERT_SYMBOLS = {
        "{": " ",
        "}": " ",
        "\"": " ",
        "\'": " ",
        "[": " ",
        "]": " ",
    }

    @staticmethod
    def translate_GUI(text, english=True):
        if not english:
            return Translate.DICT_GUI.get(text, text)
        return text

    @staticmethod
    def reverse(display, choices):
        for key in choices:
            if Translate.translate_GUI(str(key), english=False) == display:
                return key
        return display

    @staticmethod
    def text(s, english=True):
        if not isinstance(s, str):
            return s

        content = s

        for symbol, replacement in Translate.DICT_TEXT_CONVERT_SYMBOLS.items():
            content = content.replace(symbol, replacement)

        if english:
            return content

        replacements = sorted(
            Translate.DICT_TEXT.items(),
            key=lambda pair: len(pair[0]),
            reverse=True
        )

        for english_word, chinese_word in replacements:
            content = content.replace(english_word, chinese_word)

        return content

class TitleBar(QWidget):            #Title      Manager
    def __init__(self, parent_window, title=""):
        super().__init__(parent_window)
        self.parent_window = parent_window
        self.setObjectName("customTitleBar")
        self.setFixedHeight(32)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 6, 10, 6)
        layout.setSpacing(8)

        self.btn_close = QPushButton()
        self.btn_min   = QPushButton()
        self.btn_max   = QPushButton()
        self._style_light(self.btn_close, "#ff5f57")
        self._style_light(self.btn_min,   "#febc2e")
        self._style_light(self.btn_max,   "#28c840")

        self.btn_close.clicked.connect(self.parent_window.close)
        self.btn_min.clicked.connect(self.parent_window.showMinimized)
        self.btn_max.clicked.connect(self._toggle_max)

        self.title_label = QLabel(title)
        self.title_label.setObjectName("customTitleLabel")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

        #Apple Traffic Light Buttons
        layout.addWidget(self.btn_close)
        layout.addWidget(self.btn_min)
        layout.addWidget(self.btn_max)
        layout.addStretch(1)
        #Title Middle
        layout.addWidget(self.title_label)
        layout.addStretch(1)
        spacer = QWidget()
        spacer.setFixedSize(14 * 3 + 8 * 2, 14)
        spacer.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        spacer.setStyleSheet("background: transparent;")
        layout.addWidget(spacer)

        self._drag_offset = None

    @staticmethod
    def _style_light(btn, color):
        btn.setFixedSize(14, 14)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setStyleSheet(
            f"QPushButton {{ background-color:{color}; border:none;"
            f" border-radius:7px; padding:0; }}"
            f"QPushButton:hover  {{ background-color:{color}; }}"
            f"QPushButton:pressed{{ background-color:{color}; }}"
        )

    def _toggle_max(self):
        if self.parent_window.isMaximized():
            self.parent_window.showNormal()
        else:
            self.parent_window.showMaximized()

    def setTitle(self, title):
        self.title_label.setText(title)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_offset = event.globalPosition().toPoint() - self.parent_window.pos()
            event.accept()

    def mouseMoveEvent(self, event):
        if self._drag_offset is not None and (event.buttons() & Qt.MouseButton.LeftButton):
            if self.parent_window.isMaximized():
                return
            self.parent_window.move(event.globalPosition().toPoint() - self._drag_offset)
            event.accept()

    def mouseReleaseEvent(self, event):
        self._drag_offset = None

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._toggle_max()
class FramelessDialog(QDialog):     #Frameless  Manager
    def __init__(self, title="", parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        super().setWindowTitle(title)

        self._zoom_anim = None
        self._close_anim = None
        self._pending_result = None
        self.done_and_show_time=150

        # Outer: Window -> Container (container draws the rounded background)
        self._outer = QVBoxLayout(self)
        self._outer.setContentsMargins(0, 0, 0, 0)
        self._outer.setSpacing(0)

        self._container = QWidget(self)
        self._container.setObjectName("dialogContainer")
        self._outer.addWidget(self._container)

        self._inner = QVBoxLayout(self._container)
        self._inner.setContentsMargins(0, 0, 0, 0)
        self._inner.setSpacing(0)

        self._title_bar = TitleBar(self, title)
        self._title_bar.btn_min.hide()
        self._title_bar.btn_max.hide()
        self._inner.addWidget(self._title_bar)
    
    def done(self, result):
        if self._close_anim is not None:
            return

        self._pending_result = result

        geo = self.geometry()
        w = geo.width()
        h = geo.height()

        dx = int(w * 0.05) // 2
        dy = int(h * 0.05) // 2
        end_geo = QRect(
            geo.x() + dx,
            geo.y() + dy,
            w - 2 * dx,
            h - 2 * dy,
        )

        self._close_anim = QPropertyAnimation(self, b"geometry", self)
        self._close_anim.setDuration(self.done_and_show_time)
        self._close_anim.setStartValue(geo)
        self._close_anim.setEndValue(end_geo)
        self._close_anim.setEasingCurve(QEasingCurve.Type.InCubic)
        self._close_anim.finished.connect(self._finish_close)
        self._close_anim.start()


    def _finish_close(self):
        real_result = self._pending_result
        self._pending_result = None
        super().done(real_result)

    def showEvent(self, event):
        super().showEvent(event)

        final_geo = self.geometry()
        w = final_geo.width()
        h = final_geo.height()

        dx = int(w * 0.05) // 2
        dy = int(h * 0.05) // 2
        start_geo = QRect(
            final_geo.x() + dx,
            final_geo.y() + dy,
            w - 2 * dx,
            h - 2 * dy,
        )

        self.setGeometry(start_geo)

        self._zoom_anim = QPropertyAnimation(self, b"geometry", self)
        self._zoom_anim.setDuration(self.done_and_show_time)
        self._zoom_anim.setStartValue(start_geo)
        self._zoom_anim.setEndValue(final_geo)
        self._zoom_anim.setEasingCurve(QEasingCurve.Type.OutQuart)
        self._zoom_anim.start()

    def setContentLayout(self, layout):
        layout.setContentsMargins(20, 15, 20, 20)
        wrapper = QWidget()
        wrapper.setStyleSheet("background: transparent;")
        wrapper.setLayout(layout)
        self._inner.addWidget(wrapper)
    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            focus_widget = self.focusWidget()
            if isinstance(focus_widget, (QSpinBox, QLineEdit)):
                self.accept()
                event.accept()
                return
        super().keyPressEvent(event)
    def setWindowTitle(self, title):
        super().setWindowTitle(title)
        tb = getattr(self, "_title_bar", None)
        if tb is not None:
            tb.setTitle(title)
class GUI:                          #GUI        Manager
    USE_EN=True

    YES = "Yes"
    NO = "No"
    NEXT = "Next"
    BACK = "Back"
    GO = "Go"

    RESET = "Reset"
    VIEW_LOG = "View Log"
    AI_SETTINGS = "AI Settings"
    AI_MEMORY = "AI Memory Management"
    SHOW_HIDE_PET = "Show/Hide Pet"
    MUSIC_SETTINGS = "Music Settings"
    ANNOUNCEMENT = "Announcement"
    TERMINAL = "Terminal"
    VISIT_GITHUB = "Visit Github"
    CHECK_FOR_UPDATES= "Check for Updates"
    TIMEZONE = "Time Zone"

    API_KEY = "API-KEY"
    URL = "URL"
    MODEL = "MODEL"
    NAME = "NAME"

    EAT = "Eat"

    TURN_LEFT = "Turn left"
    FORWARD = "Forward"
    TURN_RIGHT = "Turn right"

    SELL_ALL = "Sell All"
    SELL = "Sell"
    BUY = "Buy"

    EXIT="Exit"

    PLAY_CARD="Play Card"
    PASS="Pass"
    ROCK="Rock"
    PAPER="Paper"
    SCISSORS="Scissors"

    NONE="None"
    RANDOM_MUSIC="Random Music"
    MP3="MP3"
    MUSIC_SETTINGS="Music Settings"
    LANGUAGES="Languages"
    CHINESE="CHINESE"
    ENGLISH="ENGLISH"

    SEE_MORE="SeeMore"

    HELP="Help"
    MONEY="Money"
    HUNGRY="Hungry"
    FAVOR="Favor"
    PET_NAME="Pet-name"
    DAY="Day"
    DATE="Date"
    INFO="Info"
    SU="Su"
    PASSWORD="Password"
    HOSTNAME="Hostname"
    ROOT_NEXT="Root-next"
    NAME="Name"

    THEME="Theme"
    DAYBREAK = "Daybreak"
    MIDNIGHT = "Midnight"
    ECLIPSE = "Eclipse"
    AZURE = "Azure"
    NEBULA = "Nebula"
    GOLDEN_HOUR = "Golden Hour"

    STREET      = [GO, BACK]
    STREET_FOUND= [YES, NO, BACK]
    STREET_IN   = [YES, NO, NEXT]
    SET_UP      = [ANNOUNCEMENT,TERMINAL,THEME,CHECK_FOR_UPDATES,SEE_MORE,BACK]
    SET_UP_AI   = [API_KEY, URL, MODEL, NAME]
    SET_UP_THEME = [MIDNIGHT, AZURE, DAYBREAK, GOLDEN_HOUR, NEBULA, ECLIPSE]
    BAG         = [EAT, BACK]
    GO_OUT      = [TURN_LEFT, FORWARD, TURN_RIGHT, BACK]
    MONEY_SHOP  = [SELL_ALL, SELL, BUY, BACK]
    SET_UP_MUSIC= [MP3,RANDOM_MUSIC,NONE]
    SET_UP_LANGUAGES=[CHINESE,ENGLISH]
    SET_UP_MORE=[RESET,AI_SETTINGS,MUSIC_SETTINGS,
                 LANGUAGES,TIMEZONE,
                 SHOW_HIDE_PET,VISIT_GITHUB,VIEW_LOG,AI_MEMORY,
                 BACK]

    MODEL_LIGHT_LABEL = """
        QLabel#infoLabel {
            font-size: 16px;
            background: #fffaf0;
            color: #4a3b2a;
            padding: 20px;
            border: 2px solid #e8d5a8;
            border-radius: 10px;
        }
        """

    MODEL_LIGHT = """
        QWidget {
            background-color: #fffdf7;
            color: #3a2e1f;
            font-family: "Microsoft YaHei";
        }
        QLabel {
            color: #3a2e1f;
            font-weight: bold;
        }
        QLineEdit {
            background-color: #ffffff;
            color: #3a2e1f;
            border: 1.5px solid #e8d5a8;
            border-radius: 6px;
            padding: 5px 8px;
        }
        QLineEdit:focus {
            border: 1.5px solid #d4a94e;
        }
        QPushButton {
            background-color: #fffdf7;
            color: #3a2e1f;
            border: 1.5px solid #e8d5a8;
            border-radius: 6px;
            padding: 8px 16px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #fff4d6;
            border: 1.5px solid #d4a94e;
            color: #8a5a00;
        }
        QPushButton:pressed {
            background-color: #f7e8c8;
            border: 1.5px solid #b8860b;
        }
        QDialog {
            background-color: #fffdf7;
        }
        QMessageBox {
            background-color: #fffdf7;
        }
        QListWidget {
            background-color: #ffffff;
            color: #3a2e1f;
            border: 1px solid #e8d5a8;
            outline: none;
        }
        QListWidget::item {
            padding: 4px;
        }
        QListWidget::item:selected {
            background-color: #f7e8c8;
            color: #3a2e1f;
        }
        QTextEdit, QPlainTextEdit {
            background-color: #ffffff;
            color: #3a2e1f;
            border: 1px solid #e8d5a8;
        }"""

    MODEL_DARK_LABEL = """
        QLabel#infoLabel {
            font-size: 16px;
            background: #252525;
            color: #f0f0f0;
            padding: 20px;
            border: 2px solid #3a3a3a;}
        """

    MODEL_DARK="""
        QWidget {
            background-color: #1e1e1e;
            color: #ffffff;
            font-family: "Microsoft YaHei";
        }
        QLabel {
            color: #f0f0f0;
            font-weight: bold;
        }
        QLineEdit {
            background-color: #2d2d2d;
            color: #ffffff;
            border: 1px solid #3a3a3a;
            border-radius: 5px;
            padding: 5px;
        }
        QLineEdit:focus {
            border: 1px solid #00bfff;
        }
        QPushButton {
            background-color: #2d2d2d;
            color: #ffffff;
            border: 1px solid #3a3a3a;
            border-radius: 8px;
            padding: 8px 15px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #3a3a3a;
            border: 1px solid #00bfff;
        }
        QPushButton:pressed {
            background-color: #1a1a1a;
        }
        QDialog {
            background-color: #1e1e1e;
        }
        QMessageBox {
            background-color: #1e1e1e;
        }
        QListWidget {
            background-color: #1e1e1e;
            color: #ffffff;
            border: 1px solid #3a3a3a;
            outline: none;
        }
        QListWidget::item {
            background-color: #1e1e1e;
            color: #ffffff;
            padding: 4px;
        }
        QListWidget::item:selected {
            background-color: #3a3a3a;
        }
        QTextEdit {
            background-color: #1e1e1e;
            color: #ffffff;
            border: 1px solid #3a3a3a;
        }
        QScrollArea {
            background-color: #1e1e1e;
            border: none;
        }
        QScrollBar:vertical {
            background: #2d2d2d;
            width: 12px;
            margin: 0px;
        }
        QScrollBar::handle:vertical {
            background: #5a5a5a;
            border-radius: 6px;
            min-height: 20px;
        }
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        QScrollBar:horizontal {
            background: #2d2d2d;
            height: 12px;
            margin: 0px;
        }
        QScrollBar::handle:horizontal {
            background: #5a5a5a;
            border-radius: 6px;
            min-width: 20px;
        }
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            width: 0px;
        }"""

    MODEL_SKY_LABEL = """
        QLabel#infoLabel {
            font-size: 16px;
            background: #e8f4fd;
            color: #0d3b66;
            padding: 20px;
            border: 2px solid #90caf9;
            border-radius: 10px;
        }
        """

    MODEL_SKY = """
        QWidget {
            background-color: #f5fbff;
            color: #0d3b66;
            font-family: "Microsoft YaHei";
        }
        QLabel {
            color: #0d3b66;
            font-weight: bold;
        }
        QLineEdit {
            background-color: #ffffff;
            color: #0d3b66;
            border: 1.5px solid #90caf9;
            border-radius: 6px;
            padding: 5px 8px;
        }
        QLineEdit:focus {
            border: 1.5px solid #2196f3;
        }
        QPushButton {
            background-color: #ffffff;
            color: #0d3b66;
            border: 1.5px solid #90caf9;
            border-radius: 6px;
            padding: 8px 16px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #e3f2fd;
            border: 1.5px solid #2196f3;
            color: #1565c0;
        }
        QPushButton:pressed {
            background-color: #bbdefb;
            border: 1.5px solid #1565c0;
        }
        QDialog {
            background-color: #f5fbff;
        }
        QMessageBox {
            background-color: #f5fbff;
        }
        QListWidget {
            background-color: #ffffff;
            color: #0d3b66;
            border: 1px solid #90caf9;
            outline: none;
        }
        QListWidget::item {
            padding: 4px;
        }
        QListWidget::item:selected {
            background-color: #bbdefb;
            color: #0d3b66;
        }
        QTextEdit, QPlainTextEdit {
            background-color: #ffffff;
            color: #0d3b66;
            border: 1px solid #90caf9;
        }
        QScrollBar:vertical {
            background: #e3f2fd;
            width: 12px;
            margin: 0px;
        }
        QScrollBar::handle:vertical {
            background: #90caf9;
            border-radius: 6px;
            min-height: 20px;
        }
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        QScrollBar:horizontal {
            background: #e3f2fd;
            height: 12px;
            margin: 0px;
        }
        QScrollBar::handle:horizontal {
            background: #90caf9;
            border-radius: 6px;
            min-width: 20px;
        }
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            width: 0px;
        }"""

    MODEL_PURPLE_LABEL = """
        QLabel#infoLabel {
            font-size: 16px;
            background: #f3e8ff;
            color: #4a148c;
            padding: 20px;
            border: 2px solid #ce93d8;
            border-radius: 10px;
        }
        """

    MODEL_PURPLE = """
        QWidget {
            background-color: #fdf7ff;
            color: #4a148c;
            font-family: "Microsoft YaHei";
        }
        QLabel {
            color: #4a148c;
            font-weight: bold;
        }
        QLineEdit {
            background-color: #ffffff;
            color: #4a148c;
            border: 1.5px solid #ce93d8;
            border-radius: 6px;
            padding: 5px 8px;
        }
        QLineEdit:focus {
            border: 1.5px solid #9c27b0;
        }
        QPushButton {
            background-color: #ffffff;
            color: #4a148c;
            border: 1.5px solid #ce93d8;
            border-radius: 6px;
            padding: 8px 16px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #f3e5f5;
            border: 1.5px solid #9c27b0;
            color: #6a1b9a;
        }
        QPushButton:pressed {
            background-color: #e1bee7;
            border: 1.5px solid #6a1b9a;
        }
        QDialog {
            background-color: #fdf7ff;
        }
        QMessageBox {
            background-color: #fdf7ff;
        }
        QListWidget {
            background-color: #ffffff;
            color: #4a148c;
            border: 1px solid #ce93d8;
            outline: none;
        }
        QListWidget::item {
            padding: 4px;
        }
        QListWidget::item:selected {
            background-color: #e1bee7;
            color: #4a148c;
        }
        QTextEdit, QPlainTextEdit {
            background-color: #ffffff;
            color: #4a148c;
            border: 1px solid #ce93d8;
        }
        QScrollBar:vertical {
            background: #f3e5f5;
            width: 12px;
            margin: 0px;
        }
        QScrollBar::handle:vertical {
            background: #ce93d8;
            border-radius: 6px;
            min-height: 20px;
        }
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        QScrollBar:horizontal {
            background: #f3e5f5;
            height: 12px;
            margin: 0px;
        }
        QScrollBar::handle:horizontal {
            background: #ce93d8;
            border-radius: 6px;
            min-width: 20px;
        }
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            width: 0px;
        }"""

    MODEL_ORANGE_LABEL = """
        QLabel#infoLabel {
            font-size: 16px;
            background: #fff3e0;
            color: #bf360c;
            padding: 20px;
            border: 2px solid #ffb74d;
            border-radius: 10px;
        }
        """

    MODEL_ORANGE = """
        QWidget {
            background-color: #fffaf3;
            color: #bf360c;
            font-family: "Microsoft YaHei";
        }
        QLabel {
            color: #bf360c;
            font-weight: bold;
        }
        QLineEdit {
            background-color: #ffffff;
            color: #bf360c;
            border: 1.5px solid #ffb74d;
            border-radius: 6px;
            padding: 5px 8px;
        }
        QLineEdit:focus {
            border: 1.5px solid #ff9800;
        }
        QPushButton {
            background-color: #ffffff;
            color: #bf360c;
            border: 1.5px solid #ffb74d;
            border-radius: 6px;
            padding: 8px 16px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #fff3e0;
            border: 1.5px solid #ff9800;
            color: #e65100;
        }
        QPushButton:pressed {
            background-color: #ffe0b2;
            border: 1.5px solid #e65100;
        }
        QDialog {
            background-color: #fffaf3;
        }
        QMessageBox {
            background-color: #fffaf3;
        }
        QListWidget {
            background-color: #ffffff;
            color: #bf360c;
            border: 1px solid #ffb74d;
            outline: none;
        }
        QListWidget::item {
            padding: 4px;
        }
        QListWidget::item:selected {
            background-color: #ffe0b2;
            color: #bf360c;
        }
        QTextEdit, QPlainTextEdit {
            background-color: #ffffff;
            color: #bf360c;
            border: 1px solid #ffb74d;
        }
        QScrollBar:vertical {
            background: #fff3e0;
            width: 12px;
            margin: 0px;
        }
        QScrollBar::handle:vertical {
            background: #ffb74d;
            border-radius: 6px;
            min-height: 20px;
        }
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        QScrollBar:horizontal {
            background: #fff3e0;
            height: 12px;
            margin: 0px;
        }
        QScrollBar::handle:horizontal {
            background: #ffb74d;
            border-radius: 6px;
            min-width: 20px;
        }
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            width: 0px;
        }"""
    

    @staticmethod
    def set_USE_EN(english: bool):
        GUI.USE_EN = english

    @staticmethod
    def _button_click(choice,   #Button close
                    window_button,
                    result):
        result[0] = choice
        window_button.accept()

    @staticmethod
    def _text_close(window_text #Big text close
                    ):
        window_text.accept()

    @staticmethod
    def _fit(dlg, min_w=320, min_h=160, title_extra=80):
        dlg.setMinimumWidth(min_w)
        dlg.setMinimumHeight(min_h)
        dlg.adjustSize()
        title_w = dlg.fontMetrics().horizontalAdvance(dlg.windowTitle()) + title_extra
        if title_w > dlg.width():
            dlg.resize(title_w, dlg.height())

    @staticmethod
    def input(word="", add_word_or_choice=None, model="msg", title="-----",
              integer_lower:int=0, integer_upper:int=100,
              integer_start=None,button_2_cols:int=3,english=None):
        if english is None:
            english = GUI.USE_EN
        add_word_or_choice = Translate.text(add_word_or_choice, english)
        word  = Translate.text(word, english)
        title = Translate.text(title, english)
        input_return = False

        if model == "msg":
            dlg = FramelessDialog(title)
            box = QVBoxLayout()
            label = QLabel(f"{word}{add_word_or_choice}")
            label.setWordWrap(True)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            box.addWidget(label)
            ok_btn = QPushButton(Translate.translate_GUI("OK", english))
            ok_btn.clicked.connect(dlg.accept)
            box.addWidget(ok_btn)
            dlg.setContentLayout(box)
            GUI._fit(dlg, min_w=360)
            dlg.exec()
            input_return = True

        elif model == "button2":
            if not add_word_or_choice:
                return None
            dlg = FramelessDialog(title)
            layout = QVBoxLayout()
            layout.addWidget(QLabel(word))
    
            grid = QGridLayout()
            grid.setSpacing(6)
            cols = button_2_cols 
            
            result = [None]
            for i, choice in enumerate(add_word_or_choice):
                display = Translate.translate_GUI(str(choice), english)
                btn = QPushButton(display)
                btn.clicked.connect(
                    lambda checked, ch=choice: GUI._button_click(ch, dlg, result)
                )
                row = i // cols
                col = i % cols
                grid.addWidget(btn, row, col)
            
            layout.addLayout(grid) 
            dlg.setContentLayout(layout)
            GUI._fit(dlg, min_w=320, min_h=200)
            dlg.exec()
            return result[0]
        
        elif model == "button":
            if not add_word_or_choice:
                return None
            dlg = FramelessDialog(title)
            layout = QVBoxLayout()
            layout.addWidget(QLabel(word))
            result = [None]
            for choice in add_word_or_choice:
                display = Translate.translate_GUI(str(choice), english)
                btn = QPushButton(display)
                btn.clicked.connect(
                    lambda checked, ch=choice: GUI._button_click(ch, dlg, result)
                )
                layout.addWidget(btn)
            dlg.setContentLayout(layout)
            GUI._fit(dlg, min_w=320, min_h=200)
            dlg.exec()
            return result[0]
        elif model == "enter":
            dlg = FramelessDialog(title)
            layout = QVBoxLayout()
            layout.setContentsMargins(20, 20, 20, 20)
            layout.addWidget(QLabel(f"{word}{add_word_or_choice}"))
            edit = QLineEdit()
            layout.addWidget(edit)
            btns = QHBoxLayout()
            ok_btn = QPushButton(Translate.translate_GUI("OK", english))
            cancel_btn = QPushButton(Translate.translate_GUI("Close", english))
            ok_btn.clicked.connect(dlg.accept)
            cancel_btn.clicked.connect(dlg.reject)
            btns.addWidget(ok_btn)
            btns.addWidget(cancel_btn)
            layout.addLayout(btns)
            dlg.setContentLayout(layout)
            GUI._fit(dlg, min_w=400)
            if dlg.exec() == QDialog.DialogCode.Accepted:
                input_return = edit.text()
            else:
                input_return = False

        elif model == "yn":
            dlg = FramelessDialog(title)
            layout = QVBoxLayout()
            layout.setContentsMargins(20, 20, 20, 20)
            layout.addWidget(QLabel(f"{word}{add_word_or_choice}"))
            btns = QHBoxLayout()
            yes_btn = QPushButton(Translate.translate_GUI("Yes", english))
            no_btn  = QPushButton(Translate.translate_GUI("No", english))
            yes_btn.clicked.connect(dlg.accept)
            no_btn.clicked.connect(dlg.reject)
            btns.addWidget(yes_btn)
            btns.addWidget(no_btn)
            layout.addLayout(btns)
            dlg.setContentLayout(layout)
            GUI._fit(dlg, min_w=360)
            return dlg.exec() == QDialog.DialogCode.Accepted

        elif model == "integer":
            if integer_start is None:
                integer_start = integer_lower
            dlg = FramelessDialog(title)
            layout = QVBoxLayout()
            layout.setContentsMargins(20, 20, 20, 20)
            layout.addWidget(QLabel(f"{word}{add_word_or_choice}"))
            spin = QSpinBox()
            spin.setRange(integer_lower, integer_upper)
            spin.setValue(integer_start)
            spin.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
            layout.addWidget(spin)
            
            btns = QHBoxLayout()
            ok_btn = QPushButton(Translate.translate_GUI("OK", english))
            cancel_btn = QPushButton(Translate.translate_GUI("Close", english))
            ok_btn.clicked.connect(dlg.accept)
            cancel_btn.clicked.connect(dlg.reject)
            
            ok_btn.setDefault(True)
            cancel_btn.setAutoDefault(False)
            
            btns.addWidget(ok_btn)
            btns.addWidget(cancel_btn)
            layout.addLayout(btns)
            dlg.setContentLayout(layout)
            GUI._fit(dlg, min_w=400)
            
            def on_enter():
                spin.interpretText()
                dlg.accept()
            spin.lineEdit().returnPressed.connect(on_enter)
            
            QTimer.singleShot(10, spin.setFocus)
            
            if dlg.exec() == QDialog.DialogCode.Accepted:
                input_return = spin.value()
            else:
                input_return = False

        elif model == "text":
            dlg = FramelessDialog(title)
            layout = QVBoxLayout()
            layout.setContentsMargins(20, 20, 20, 20)
            layout.setSpacing(10)

            full_text = f"{word}{add_word_or_choice}"
            matches = []

            if "||" in full_text:
                blocks = full_text.split("||")
                for block in blocks:
                    if "|" in block:
                        sec_title, sec_body = block.split("|", 1)
                    else:
                        sec_title = block
                        sec_body = ""
                    matches.append((sec_title.strip(), sec_body.strip()))
            else:
                pattern = re.compile(r'^(V<-.*?->)\s*(.*)$', re.MULTILINE)
                matches = pattern.findall(full_text)
            if len(matches) >= 2:
                scroll = QScrollArea()
                scroll.setWidgetResizable(True)
                scroll.setFrameShape(QFrame.Shape.NoFrame)
                scroll.setStyleSheet("QScrollArea { background: transparent; }")

                inner = QWidget()
                inner.setStyleSheet("background: transparent;")
                vbox = QVBoxLayout(inner)
                vbox.setContentsMargins(0, 0, 0, 0)
                vbox.setSpacing(4)

                sections_widgets = []

                for sec_title, sec_body in matches:
                    display_title = sec_title.replace("|", "\n")
                    btn = QPushButton(f"▶ {display_title}")
                    btn.setCheckable(True)
                    btn.setStyleSheet(
                        "QPushButton { text-align: left; padding: 6px 10px; }"
                    )
                    if "\n" in display_title:
                        lines = display_title.count("\n") + 1
                        btn.setMinimumHeight(24 + lines * 16)

                    body_lbl = QLabel(sec_body)
                    body_lbl.setWordWrap(True)
                    body_lbl.setStyleSheet(
                        "QLabel { background: rgba(128,128,128,0.10); "
                        "padding: 8px; border-radius: 6px; }"
                    )
                    body_lbl.hide()

                    def make_toggle(b=btn, l=body_lbl, t=display_title):
                        def _toggle(checked):
                            l.setVisible(checked)
                            b.setText(f"{'▼' if checked else '▶'} {t}")
                        return _toggle

                    btn.toggled.connect(make_toggle())
                    vbox.addWidget(btn)
                    vbox.addWidget(body_lbl)
                    sections_widgets.append((btn, body_lbl))

                vbox.addStretch(1)
                scroll.setWidget(inner)
                layout.addWidget(scroll, 1)

                bottom = QHBoxLayout()

                btn_expand_all = QPushButton(
                    Translate.translate_GUI("Expand All", english)
                )
                btn_collapse_all = QPushButton(
                    Translate.translate_GUI("Collapse All", english))
                btn_close = QPushButton(
                    Translate.translate_GUI("Close", english)
                )

                def expand_all():
                    for b, _ in sections_widgets:
                        b.setChecked(True)

                def collapse_all():
                    for b, _ in sections_widgets:
                        b.setChecked(False)

                btn_expand_all.clicked.connect(expand_all)
                btn_collapse_all.clicked.connect(collapse_all)
                btn_close.clicked.connect(dlg.accept)

                bottom.addWidget(btn_expand_all)
                bottom.addWidget(btn_collapse_all)
                bottom.addStretch(1)
                bottom.addWidget(btn_close)
                layout.addLayout(bottom)

            else:
                text_edit = QTextEdit()
                text_edit.setPlainText(full_text)
                text_edit.setReadOnly(True)
                layout.addWidget(text_edit)

                btn_close = QPushButton(
                    Translate.translate_GUI("Close", english)
                )
                btn_close.clicked.connect(dlg.accept)
                layout.addWidget(btn_close)

            dlg.setContentLayout(layout)
            GUI._fit(dlg, min_w=600, min_h=400)
            dlg.exec()
            input_return = full_text
        return input_return

class GamePaths:                    #Path       Manager
    FATHER_DIR="file_date"
    USER_PATH=f"{FATHER_DIR}/.save.json"
    PET_PATH=f"{FATHER_DIR}/.pet_date.json"
    AI_PATH=f"{FATHER_DIR}/.AI_date.json"
    TERMINAL_PATH=f"{FATHER_DIR}/.terminal.json"
    SETTINGS_PATH=f"{FATHER_DIR}/.settings.json"
    MUSIC_PATH=f"{FATHER_DIR}/music.mp3"
    PET_PNG_PATH=f"{FATHER_DIR}/pet.png"
    TXT_PATH=f"{FATHER_DIR}/date.txt"
class GameDict:                     #Dict       Manager
    BACKPACK_INIT={
        "apple": 0, "banana": 0, "chicken": 0,
        "beef": 0, "pork": 0, "shrimp": 0,
        "tofu": 0, "noodle": 0, "pasta": 0,
        "cheese": 0, "yogurt": 0, "butter": 0,
        "jam": 0, "honey": 0, "oat": 0,
        "barley": 0, "quinoa": 0, "lentil": 0,
        "pea": 0, "carrot": 0, "potato": 0,
        "tomato": 0, "onion": 0, "garlic": 0,
        "ginger": 0
        }
    HUNT_SHOP = {
        "broken_light": 0,
        "broken_car": 0,
        "broken_phone": 0,
        "broken_computer": 0,
        "broken_tv": 0,
        "broken_furniture": 0,
        }
    USER={"name": "", "day": 1, "money": 0, "pet":"",
            "backpack":BACKPACK_INIT.copy(),"hunt_shop_backpack":HUNT_SHOP.copy()}
    TERMINAL={"localhost":"localhost","password":"","root_next":0}
    AI={"NAME":"AI","APIKEY":"","URL":"","MODEL":"","LAST":{}}
    PET={"favor":0,"hungry": 40,"hungry_feel":1,"emoji":"^&^"}
    SETTINGS={"open_mp3":1,"english":1,"time":"","add_time":0,"theme":"Auto"}
class ShopDict:                     #ShopDict   Manager
    FOOD_SHOP={
        "apple": [25, 55],
        "banana": [35, 65],
        "chicken": [55, 85],
        "beef": [75, 105],
        "pork": [65, 95],
        "shrimp": [85, 115],
        "tofu": [15, 45],
        "noodle": [25, 55],
        "pasta": [35, 65],
        "cheese": [45, 75],
        "yogurt": [25, 55],
        "butter": [35, 65],
        "jam": [15, 45],
        "honey": [45, 75],
        "oat": [15, 45],
        "barley": [25, 55],
        "quinoa": [55, 85],
        "lentil": [25, 55],
        "pea": [15, 45],
        "carrot": [5, 35],
        "potato": [15, 45],
        "tomato": [25, 55],
        "onion": [5, 35],
        "garlic": [15, 45],
        "ginger": [25, 55]
        }
    MONEY_SHOP={
        "broken_light":[30,50],
        "broken_car":[4000,6000],
        "broken_phone":[1000,2000],
        "broken_computer":[3000,5000],
        "broken_tv":[2000,4000],
        "broken_furniture":[100,300],
        }

class VersionCal:                   #Version    Manager
    STABLE="Stable"
    ALPHA="Alpha"
    VERSION_NUMBER="2.4.0"
    VERSION=f"V{VERSION_NUMBER}-{STABLE}"
    URL="https://github.com/yun-python/Terra-Pet-Game"
    URL_TAG=f"{URL}/releases/latest"

    @staticmethod
    def get_latest_tag():
        r = requests.get(VersionCal.URL_TAG, allow_redirects=True, timeout=10)
        r.raise_for_status()
        return r.url.rstrip("/").rsplit("/", 1)[-1]
    
    @staticmethod
    def check_update():
        try:
            tag = VersionCal.get_latest_tag()
            latest = tag.lstrip("vV")
            if version.parse(latest) > version.parse(VersionCal.VERSION_NUMBER):
                return True,tag
            return False,tag
        except requests.RequestException:
            return "ERROR", "Error occurred while checking for updates"
class TimeCal:                      #Time       Manager
    @staticmethod
    def time_zone_cal_patch(hour: int, day: int, add_time: int):
        hour = hour + add_time
        while hour >= 24:
            hour -= 24
            day += 1
        while hour < 0:
            hour += 24
            day -= 1
        am_or_pm = "am" if hour < 12 else "pm"
        return hour, day, am_or_pm
    @staticmethod
    def now_time(add_time=0):  # time
        time_now_is = gmtime()
        year = time_now_is[0]
        month = time_now_is[1]
        day = time_now_is[2]
        hour = time_now_is[3]
        minute = time_now_is[4]
        second = time_now_is[5]
        hour,day,am_or_pm=TimeCal.time_zone_cal_patch(hour,day,add_time)
        time_now = {"year": year, "month": month, "day": day, "hour": hour, "am_or_pm": am_or_pm, "minute": minute, "second": second}
        time_now_text = f"{year:04d}-{month:02d}-{day:02d} {hour:02d}:{minute:02d}:{second:02d}"
        return time_now,time_now_text

    @staticmethod
    def now_time_1am_or_2pm(add_time=0):
        time_now_is = gmtime()
        hour = time_now_is[3]
        hour,day,am_or_pm=TimeCal.time_zone_cal_patch(hour,0,add_time)
        if am_or_pm=="am":
            am_or_pm=1
        if am_or_pm=="pm":
            am_or_pm=2
        return am_or_pm

    @staticmethod
    def get_color_index(add_time=0):
        hour = TimeCal.now_time(add_time)[0]["hour"]
        if hour < 4:
            return 1
        elif hour < 9:
            return 2
        elif hour < 14:
            return 3
        elif hour < 19:
            return 4
        else:
            return 5
    @staticmethod
    def get_year_to_day():
        time_now_is = gmtime() 
        year = time_now_is[0]
        month = time_now_is[1] 
        day = time_now_is[2]
        return {"year":year,"month":month,"day":day}

    @staticmethod
    def time_to_now_gap(time):
        time_now=TimeCal.get_year_to_day()
        date1 = date(time["year"], time["month"], time["day"])
        date2 = date(time_now["year"], time_now["month"], time_now["day"])
        gap = date2 - date1
        return abs(gap.days)
class Music:                        #Music      Manager
    freqs = [261.63, 293.66, 329.63, 349.23, 392.00, 440.00, 493.88]
    _sound = None
    _initialized = False
    _mp3_music=False
    _random_music=False
    @classmethod
    def _init_mixer(cls):
        if not cls._initialized:
            pygame.mixer.init(frequency=44100, size=-16, channels=1)
            cls._initialized = True

    @staticmethod
    def make_tone(frequency):
        duration = 0.3
        sample_rate = 44100
        gap = 0.05
        samples = int(sample_rate * duration)
        gap_samples = int(sample_rate * gap)
        wave = array("h", (
            int(32767 * sin(2 * pi * frequency * i / sample_rate))
            for i in range(samples)
        ))
        silence = array("h", [0]) * gap_samples
        wave.extend(silence)
        return wave

    @classmethod
    def play_random_music_loop(cls):
        cls._init_mixer()
        full_wave = array("h")
        for f in Music.freqs:
            full_wave.extend(cls.make_tone(f))
        cls._sound = pygame.mixer.Sound(buffer=full_wave.tobytes())
        cls._sound.play(-1)
        cls._random_music=True
    @classmethod
    def stop_random_music(cls):
        if cls._sound:
            cls._sound.stop()
            cls._sound = None
            Music._initialized = False
            pygame.mixer.quit()

    @classmethod
    def play_mp3_loop(cls,filepath):
        try:
            pygame.mixer.init()
            pygame.mixer.music.load(str(filepath)) 
            pygame.mixer.music.play(-1)
            cls._mp3_music=True
        except (mp3_error,FileNotFoundError):
            return CustomTxt.MUSIC_ERROR

    @classmethod
    def stop_mp3(cls):
        try:
            cls._sound = None
            Music._initialized = False
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except mp3_error:
            pass
    @classmethod
    def easy_stop(cls):
        if cls._mp3_music:
            cls.stop_mp3()
        elif cls._random_music:
            cls.stop_random_music()
class JsonSaveAndRead:              #json       Manager
    def __init__(self,file_path,init_date):
        self.init_date=init_date
        self.path=Path(file_path)
        self.file_check()

    def file_check(self):#Check file
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            with open(self.path,"w", encoding="utf-8") as f:
                dump(self.init_date, f, ensure_ascii=False)
            return False
        
        try:
            with self.path.open("r+", encoding="utf-8") as file:
                file_try = load(file)
                if not isinstance(file_try, dict):
                    self.init_to_film()
            return True
        except (JSONDecodeError, ValueError, EOFError):
            self.init_to_film()
            return False


    def init_to_film(self):     #Format file
        with open(self.path,"r+",encoding="UTF-8") as file:
            file.seek(0)
            file.truncate(0)
            dump(self.init_date,file,ensure_ascii=False)

    def save_to_file(self, key, value):  #Json value save
        with open(self.path,"r+",encoding="UTF-8") as file:
            filelist=load(file)
            filelist[key]=value
            file.seek(0)
            file.truncate(0)
            dump(filelist, file, ensure_ascii=False)

    def read_from_file(self, key):       #Json value load
        with open(self.path,"r+",encoding="UTF-8") as file:
            file.seek(0)
            save_file_list=load(file)
            if not save_file_list:
                self.init_to_film()
            return save_file_list.get(key,"")


    def update(self, **kwargs):         #Json value batch save
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data = load(f)
        except (FileNotFoundError, JSONDecodeError):
            data = self.init_date.copy()
        data.update(kwargs)
        with open(self.path, "w", encoding="utf-8") as f:
            dump(data, f, ensure_ascii=False)

    def read_all(self):                 #Json value batch load
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data = load(f)
            if not isinstance(data, dict):
                return self.init_date.copy()
            return data
        except (FileNotFoundError, JSONDecodeError, ValueError, EOFError):
            return self.init_date.copy()
class TxtSaveAndRead:               #txt        Manager
    def __init__(self,file_path):
        self.path=Path(file_path)
        self.file_check()

    def file_check(self):#Check file
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            with self.path.open("w", encoding="UTF-8") as f:
                pass
            return None

    def read(self):
        with open(self.path,"r+",encoding="UTF-8") as file:
            file.seek(0)
            return file.read()

    def add_save(self,add_word,error=False,add_time:int=0):
        with open(self.path,"a+",encoding="UTF-8") as file:
            word=f"<{TimeCal.now_time(add_time)[1]}>\t<{add_word}>"
            if error:
                word=f"{word}<<--Error"
            word=f"{word}\n"
            file.write(word)

    def init_file(self):
        with open(self.path,"r+",encoding="UTF-8") as file:
            file.seek(0)
            file.truncate(0)

    def write(self,word):
        self.init_file()
        with open(self.path,"w+",encoding="UTF-8") as file:
            file.write(word)
class CustomTxt:                    #text       Manager
    GAME_NAME_SUFFIX="Infinite"
    GAME_NAME_PREFIX="Terra"
    GAME_NAME_SIMPLE=f"{GAME_NAME_PREFIX}-{GAME_NAME_SUFFIX}"
    GAME_NAME_ALL=f"{GAME_NAME_PREFIX}-{GAME_NAME_SUFFIX}-{VersionCal.VERSION}"
    TITLE_SOL=f"{GAME_NAME_SIMPLE}-Sol"
    TITLE_LUNA=f"{GAME_NAME_SIMPLE}-Luna"
    COPYRIGHT_BOOK="GPL-V3"
    URL=VersionCal.URL
    UPDATE =(
    "V<-2.4.5->Merged the 'Stroll' and 'Treasure Hunt' games\n"
    "V<-2.4.4->GUI: Migrated from PyQt5 to PyQt6 for compatibility with newer Python interpreters\n"
    "V<-2.4.3->Optimized the TEXT window display method and redesigned its window scaling animation\n"
    "V<-2.4.2->Created a custom title bar (Apple-style traffic-light buttons)\n"
    "V<-2.4.1->AI found and corrected a spelling error in the code\n"
    "V<-2.4.0->Prices are also random when buying food\n"
    "V<-2.3.9->Optimized file IO\n"
    "V<-2.3.8->Optimized theme names (sound better!)\n"
    "V<-2.3.7->Added new color themes, removed original white, optimized theme refresh logic\n"
    "V<-2.3.6->Added update check feature and optimized settings interface display\n"
    "V<-2.3.5->Optimized Chinese localization, custom time zone, and selectable eating quantity\n"
    "V<-2.3.4->Themes can be adjusted manually/automatically\n"
    "V<-2.3.3->Optimized list display format\n"
    "V<-2.3.2->Optimized translation feature\n"
    "V<-2.3.1->Debugged basic constants\n"
    "V<-2.3.0->Optimized translation list\n"
    "V<-2.2.9->Added 2 languages (Chinese and English)\n"
    "V<-2.2.8->English-localized game\n"
    "V<-2.2.7->Improved basic translation class\n"
    "V<-2.2.6->Wrote basic translation class\n"
    "V<-2.2.5->Double-click to hide/show main window\n"
    "V<-2.2.4->Pet randomly wanders and is draggable\n"
    "V<-2.2.3->Pet can use external images\n"
    "V<-2.2.2->Consulted AI (learned how to remove borders and put it into use)\n"
    "V<-2.2.1->Wrote pet class\n"
    "V<-2.2.0->Minor optimization of common features\n"
    "V<-2.1.9->Renamed terminal to STL Shell (Sol-Terra-Luna-Shell)\n"
    "V<-2.1.8->Officially renamed to Terra-Infinite\n"
    "V<-2.1.7->Improved adventurer shop interface\n"
    "V<-2.1.6->Added treasure hunt items like broken light\n"
    "V<-2.1.5->Added Sell All feature\n"
    "V<-2.1.4->Optimized shop random prices\n"
    "V<-2.1.3->Fixed treasure hunt backpack display error\n"
    "V<-2.1.2->Adjusted terminal command hints\n"
    "V<-2.1.1->Organized treasure hunt related code\n"
    "V<-2.1.0->Added treasure hunt and other games\n"
    "V<-2.0.9->Organized project file structure\n"
    "V<-2.0.8->Optimized startup speed\n"
    "V<-2.0.7->Optimized file reading speed\n"
    "V<-2.0.6->Standardized log format\n"
    "V<-2.0.5->Fixed an overlooked error\n"
    "V<-2.0.4->Corrected variable naming and comments\n"
    "V<-2.0.3->Organized save file reading and writing logic\n"
    "V<-2.0.2->Fixed occasional crash issue\n"
    "V<-2.0.1->Unified code indentation and style\n"
    "V<-2.0.0->Stability and optimization\n"
    "V<-1.9.9->Optimized terminal input experience\n"
    "V<-1.9.8->Improved Terminal command help\n"
    "V<-1.9.7->Added su switch identity feature\n"
    "V<-1.9.6->Added root-next permanent permission\n"
    "V<-1.9.5->Added file for recording pet data\n"
    "V<-1.9.4->Terminal supports up/down keys for history\n"
    "V<-1.9.3->Fixed terminal cursor out-of-bounds issue\n"
    "V<-1.9.2->Added hostname and password commands\n"
    "V<-1.9.1->Split terminal and main program\n"
    "V<-1.9.0->Added virtual terminal\n"
    "V<-1.8.9->Log records play count\n"
    "V<-1.8.8->Log records error messages\n"
    "V<-1.8.7->Log sorted by timestamp\n"
    "V<-1.8.6->Organized log output format\n"
    "V<-1.8.5->Enhanced logging feature\n"
    "V<-1.8.4->Log supports Chinese display\n"
    "V<-1.8.3->Added log viewing entry\n"
    "V<-1.8.2->Fixed log overwrite issue\n"
    "V<-1.8.1->Added log file path constant\n"
    "V<-1.8.0->Added logging feature\n"
    "V<-1.7.9->Optimized random audio loop playback\n"
    "V<-1.7.8->Added external MP3 playback support\n"
    "V<-1.7.7->Compatible with Linux path separators\n"
    "V<-1.7.6->Can use random audio\n"
    "V<-1.7.5->Compatible with both Linux and Windows systems\n"
    "V<-1.7.4->Switched to tree file structure\n"
    "V<-1.7.3->Music can now play normally\n"
    "V<-1.7.2->Introduced Pygame audio module (switched to another one)\n"
    "V<-1.7.1->Removed audio library due to compatibility issues\n"
    "V<-1.7.0->Introduced audio library (for playing music)\n"
    "V<-1.6.9->Optimized AI memory auto-cleanup\n"
    "V<-1.6.8->Added AI settings entry\n"
    "V<-1.6.7->Added AI name and model configuration\n"
    "V<-1.6.6->Added AI dialogue\n"
    "V<-1.6.5->Integrated OpenAI interface\n"
    "V<-1.6.4->Improved day/night theme colors\n"
    "V<-1.6.3->Adjusted font and spacing\n"
    "V<-1.6.2->Added button hover effect\n"
    "V<-1.6.1->Split window and logic\n"
    "V<-1.6.0->Used Qt(PyQt) as UI and rewrote to replace old UI\n"
    "V<-1.5.9->Organized GUI and game logic layering\n"
    "V<-1.5.8->Tried various GUIs\n"
    "V<-1.5.7->Encapsulated text input function\n"
    "V<-1.5.6->Encapsulated player and pet state classes\n"
    "V<-1.5.5->Encapsulated shop and shopping logic\n"
    "V<-1.5.4->Encapsulated game run entry\n"
    "V<-1.5.3->Split operation Manager classes\n"
    "V<-1.5.2->Unified function and variable naming\n"
    "V<-1.5.1->Organized old scripts into class structure\n"
    "V<-1.5.0->Main program rewritten using classes\n"
    "V<-1.4.9->Fixed card play order issue\n"
    "V<-1.4.8->Optimized AI card play logic\n"
    "V<-1.4.7->Added card win/loss rewards\n"
    "V<-1.4.6->Organized card point mapping\n"
    "V<-1.4.5->Card script officially migrated to pet game 1.45\n"
    "V<-1.4.4->Shop supports continuous purchase\n"
    "V<-1.4.3->Optimized insufficient money prompt\n"
    "V<-1.4.2->Added shopping log records\n"
    "V<-1.4.1->Adjusted shop random appearance probability\n"
    "V<-1.4.0->Added (optimized) continuous purchase function on food purchase page\n"
    "V<-1.3.9->Optimized reset process prompt\n"
    "V<-1.3.8->Optimized announcement\n"
    "V<-1.3.7->Announcement displays version\n"
    "V<-1.3.6->Added version update log list\n"
    "V<-1.3.5->Optimized announcement and reset\n"
    "V<-1.3.4->Optimized favor calculation\n"
    "V<-1.3.3->Slight favor increase when shopping\n"
    "V<-1.3.2->Favor increase when eating\n"
    "V<-1.3.1->Added pet favor field\n"
    "V<-1.3.0->Added favor increase when shopping and eating\n"
    "V<-1.2.9->Added pet hunger display\n"
    "V<-1.2.8->Added emotion emoji switching\n"
    "V<-1.2.7->Backpack items support eating\n"
    "V<-1.2.6->Shop purchases are written to backpack\n"
    "V<-1.2.5->Fixed issue where food purchase page could not be exited\n"
    "V<-1.2.4->Added food type list\n"
    "V<-1.2.3->Backpack displays item quantity\n"
    "V<-1.2.2->Added money and day display\n"
    "V<-1.2.1->Added player and pet names\n"
    "V<-1.2.0->Added rich content\n"
    "V<-1.1.9->Added main loop and exit button\n"
    "V<-1.1.8->Split save and load files\n"
    "V<-1.1.7->Added JSON save\n"
    "V<-1.1.6->Added player state dictionary\n"
    "V<-1.1.5->Added basic button layout\n"
    "V<-1.1.4->Added money and day system\n"
    "V<-1.1.3->Added pet display area\n"
    "V<-1.1.2->Introduced EasyGUI module (old style)\n"
    "V<-1.1.1->Initialized project files\n"
    "V<-1.1.0->Completed basic framework\n")

    UPDATE_CHINESE = (
    "V<-2.4.5->游戏合并 逛街 和 寻宝\n"
    "V<-2.4.4->GUI: PyQt5-->PyQt6 兼容 Python 较新解释器\n"
    "V<-2.4.3->优化 TEXT窗口 在显示时的方式 重做 窗口缩放动画\n"
    "V<-2.4.2->自己制作 标题栏(仿Apple 红绿灯)\n"
    "V<-2.4.1->AI发现了代码中的一个 拼写错误已改正\n"
    "V<-2.4.0->在买食物时 价格也随机\n"
    "V<-2.3.9->优化 文件IO\n"
    "V<-2.3.8->优化 主题名称(好听!)\n"
    "V<-2.3.7->添加 新的颜色主题 去除原始的白色 优化主题刷新逻辑\n"
    "V<-2.3.6->添加 检查更新功能并优化设置界面的显示\n"
    "V<-2.3.5->优化 中文化和自定义时区和进食数量可选择\n"
    "V<-2.3.4->主题 可以手动/自动调节\n"
    "V<-2.3.3->优化 列表显示格式\n"
    "V<-2.3.2->优化 翻译功能\n"
    "V<-2.3.1->调试 基础常量\n"
    "V<-2.3.0->优化 翻译列表\n"
    "V<-2.2.9->添加 2种语言(中文和英文)\n"
    "V<-2.2.8->英文化 游戏\n"
    "V<-2.2.7->完善 基础翻译类\n"
    "V<-2.2.6->写 基础翻译类\n"
    "V<-2.2.5->双击 隐藏/显示 主窗口\n"
    "V<-2.2.4->宠物 随机游走 且 可拖动\n"
    "V<-2.2.3->宠物可以 使用外部图片\n"
    "V<-2.2.2->咨询AI(了解如何 去除边框 并投入使用)\n"
    "V<-2.2.1->编写 宠物类\n"
    "V<-2.2.0->小幅度 优化常用功能\n"
    "V<-2.1.9->终端改名 STL Shell (Sol-Terra-Luna-Shell)\n"
    "V<-2.1.8->正式改名 Terra-Infinite\n"
    "V<-2.1.7->完善 冒险家商店的界面\n"
    "V<-2.1.6->新增 破灯等寻宝物品\n"
    "V<-2.1.5->加入 一键卖光功能\n"
    "V<-2.1.4->优化 商店随机价格\n"
    "V<-2.1.3->修复 寻宝背包的显示错误\n"
    "V<-2.1.2->调整 终端命令提示\n"
    "V<-2.1.1->整理 寻宝相关代码\n"
    "V<-2.1.0->添加 寻宝等Game\n"
    "V<-2.0.9->整理 项目文件结构\n"
    "V<-2.0.8->优化 启动速度\n"
    "V<-2.0.7->优化 文件读取 的速度\n"
    "V<-2.0.6->规范 日志格式\n"
    "V<-2.0.5->修复 一个没重视的Error\n"
    "V<-2.0.4->修正 变量命名与注释\n"
    "V<-2.0.3->整理 存档文件读写逻辑\n"
    "V<-2.0.2->修复 偶尔出现的崩溃问题\n"
    "V<-2.0.1->统一 代码缩进与风格\n"
    "V<-2.0.0->稳定及优化\n"
    "V<-1.9.9->优化 终端输入体验\n"
    "V<-1.9.8->完善 Terminal 命令帮助\n"
    "V<-1.9.7->加入 su 切换身份功能\n"
    "V<-1.9.6->加入 root-next 永久权限\n"
    "V<-1.9.5->加入 记录宠物的文件\n"
    "V<-1.9.4->终端 支持上/下键调历史\n"
    "V<-1.9.3->修复 终端光标越界的问题\n"
    "V<-1.9.2->加入 hostname与password 命令\n"
    "V<-1.9.1->拆分 终端与主程序\n"
    "V<-1.9.0->加入 虚拟终端\n"
    "V<-1.8.9->日志 记录 游玩次数\n"
    "V<-1.8.8->日志 记录 错误信息\n"
    "V<-1.8.7->日志按 时间戳 排列\n"
    "V<-1.8.6->整理 日志输出格式\n"
    "V<-1.8.5->丰富 日志功能\n"
    "V<-1.8.4->日志 支持中文显示\n"
    "V<-1.8.3->加入 日志查看入口\n"
    "V<-1.8.2->修复 日志覆盖写入的问题\n"
    "V<-1.8.1->加入 日志文件路径常量\n"
    "V<-1.8.0->加入 日志功能\n"
    "V<-1.7.9->优化 随机音频 循环播放\n"
    "V<-1.7.8->添加 外部MP3 播放支持\n"
    "V<-1.7.7->兼容 Linux 路径分隔符\n"
    "V<-1.7.6->可以使用 随机音频\n"
    "V<-1.7.5->同时贴合 Linux 和 Windows 系统\n"
    "V<-1.7.4->改用 树型文件结构\n"
    "V<-1.7.3->可以正常放音乐\n"
    "V<-1.7.2->引入 Pygame 音频模块(换了一个)\n"
    "V<-1.7.1->因 兼容性问题 砍掉 音频库\n"
    "V<-1.7.0->引入 音频库 (放音乐)\n"
    "V<-1.6.9->优化 AI记忆自动清理\n"
    "V<-1.6.8->加入 AI设置入口\n"
    "V<-1.6.7->加入 AI名称 与 模型配置\n"
    "V<-1.6.6->添加 AI对话\n"
    "V<-1.6.5->接入 OpenAI接口\n"
    "V<-1.6.4->完善 白天黑夜主题配色\n"
    "V<-1.6.3->调整 字体与间距\n"
    "V<-1.6.2->新增 按钮悬停效果\n"
    "V<-1.6.1->拆分 窗口与逻辑\n"
    "V<-1.6.0->用 Qt(PyQt) 作为UI 并改写 替代旧UI\n"
    "V<-1.5.9->整理 GUI与游戏逻辑分层\n"
    "V<-1.5.8->尝试 各种GUI\n"
    "V<-1.5.7->封装 文本输入函数\n"
    "V<-1.5.6->封装 玩家与宠物状态类\n"
    "V<-1.5.5->封装 商店与购物逻辑\n"
    "V<-1.5.4->封装 游戏运行入口\n"
    "V<-1.5.3->拆分 操作管理类\n"
    "V<-1.5.2->统一 函数与变量 命名\n"
    "V<-1.5.1->整理旧脚本为 类 结构\n"
    "V<-1.5.0->主程序用 类 改写\n"
    "V<-1.4.9->修复 卡牌出牌顺序问题\n"
    "V<-1.4.8->优化 AI出牌逻辑\n"
    "V<-1.4.7->加入 卡牌胜负奖励\n"
    "V<-1.4.6->整理 卡牌点数映射\n"
    "V<-1.4.5->卡牌脚本 正式迁移pet game1.45\n"
    "V<-1.4.4->商店 支持连续购买\n"
    "V<-1.4.3->优化 金钱不足的提示\n"
    "V<-1.4.2->加入 购物日志记录\n"
    "V<-1.4.1->调整 商店随机出现概率\n"
    "V<-1.4.0->新增 (优化)了食物购买页面持续购买的功能\n"
    "V<-1.3.9->优化 重置流程提示\n"
    "V<-1.3.8->公告 优化\n"
    "V<-1.3.7->公告 显示版本\n"
    "V<-1.3.6->加入 版本更新日志列表\n"
    "V<-1.3.5->对 公告及重置进行了优化\n"
    "V<-1.3.4->优化好感计算\n"
    "V<-1.3.3->逛街时 好感小幅提升\n"
    "V<-1.3.2->进食时 好感增加\n"
    "V<-1.3.1->加入 宠物好感字段\n"
    "V<-1.3.0->新增 在逛街及进食时增加好感\n"
    "V<-1.2.9->加入 宠物饥饿 度显示\n"
    "V<-1.2.8->加入 情绪表情 切换\n"
    "V<-1.2.7->背包物品 支持食用\n"
    "V<-1.2.6->商店购买后 写入背包\n"
    "V<-1.2.5->修复 食物购买页面退不出来的问题\n"
    "V<-1.2.4->加入 食物种类列表\n"
    "V<-1.2.3->背包显示 物品数量\n"
    "V<-1.2.2->加入 金钱与天数显示\n"
    "V<-1.2.1->加入 玩家与宠物名字\n"
    "V<-1.2.0->添加 丰富内容\n"
    "V<-1.1.9->加入 主循环与退出按钮\n"
    "V<-1.1.8->拆分 保存与读取文件\n"
    "V<-1.1.7->加入 JSON 存档\n"
    "V<-1.1.6->加入 玩家状态字典\n"
    "V<-1.1.5->加入 基础按钮布局\n"
    "V<-1.1.4->加入 金钱与天数系统\n"
    "V<-1.1.3->加入 宠物显示区\n"
    "V<-1.1.2->引入 EasyGUI模块(老画风)\n"
    "V<-1.1.1->初始化 项目文件\n"
    "V<-1.1.0->完成 基本框架\n")
    
    LINE = "=" * 46

    ANNOUNCEMENT = (
        f"{LINE}\n"
        f"Version   : {GAME_NAME_ALL}\n"
        f"Copyright : {COPYRIGHT_BOOK}\n"
        f"{LINE}\n"
        f"{UPDATE}"
    )
    ANNOUNCEMENT_CHINESE = (
        f"{LINE}\n"
        f"版本 : {GAME_NAME_ALL}\n"
        f"版权 : {COPYRIGHT_BOOK}\n"
        f"{LINE}\n"
        f"{UPDATE_CHINESE}"
    )
    AI_WIFI_ERROR="WifiError in AI-chat"
    UPDATE_WIFI_ERROR="WifiError in check for update"
    AI_OPENAI_ERROR="OpenAIError in AI-chat"
    MUSIC_ERROR="Did not use mp3"
    SETTING_AI="Setting AI-chat"
    OVER_GAME="CLOSE Pet Game"
    OPEN_GAME="OPEN Pet game"
    SETTING_MUSIC="Setting Music"
    AI_AUTO_REMOVE="AI-chat-List Auto-Remove"
    MONEY_NOT_ENOUGH="Money not enough"
    PLAY="Play"        
    BACKPACK_EMPTY="Backpack is empty"
    PET_PNG_ERROR="Image not found.|using text instead." \
    "Please add pet.png to the file_date folder. "
    MP3_ERROR="Audio file not found.|Silent mode enabled." \
    "Please add music.mp3 to the file_date folder."
class GameState:                    #Game       Manager
    def __init__(self, user_date,pet_date,terminal_date,settings_date):
        if not isinstance(user_date, JsonSaveAndRead):
            raise TypeError("Error")
        if not isinstance(pet_date, JsonSaveAndRead):
            raise TypeError("Error")
        if not isinstance(terminal_date, JsonSaveAndRead):
            raise TypeError("Error")
        if not isinstance(settings_date, JsonSaveAndRead):
            raise TypeError("Error")
        self.user_date=user_date
        self.pet_date=pet_date  
        self.terminal_date=terminal_date
        self.settings_date=settings_date

        self.name = ""
        self.money = 0
        self.day = 0
        self.pet = ""
        self.backpack = GameDict.BACKPACK_INIT.copy()
        self.hunt_shop_backpack=GameDict.HUNT_SHOP.copy()

        self.favor = 0
        self.hungry = 40
        self.hungry_feel = 1
        self.emoji = "^&^"

        self.password = ""
        self.localhost = "localhost"
        self.root_next = 0

        self.last_state = None
        self.english = 1
        self.add_time = 0
        self.open_mp3 = 1
        self.theme = "Auto"
    def load(self):
        try:
            
            user_data = self.user_date.read_all()
            pet_data = self.pet_date.read_all()
            terminal_data = self.terminal_date.read_all()
            settings_date = self.settings_date.read_all()

            self.name = user_data.get("name", "")
            self.day = user_data.get("day", 0)
            self.money = user_data.get("money", 0)
            self.pet = user_data.get("pet", "")
            self.backpack = user_data.get("backpack") or GameDict.BACKPACK_INIT.copy()
            self.hunt_shop_backpack = user_data.get("hunt_shop_backpack") or GameDict.HUNT_SHOP.copy()

            self.favor = pet_data.get("favor", 0)
            self.hungry = pet_data.get("hungry", 40)
            self.hungry_feel = pet_data.get("hungry_feel", 1)
            self.emoji = pet_data.get("emoji", "^&^")
            
            self.localhost = terminal_data.get("localhost", "localhost")
            self.password = terminal_data.get("password", "")
            self.root_next = terminal_data.get("root_next", 0)

            self.last_state = settings_date.get("last_state", None)
            self.open_mp3 = settings_date.get("open_mp3", 1)
            self.english = settings_date.get("english", 1)
            self.add_time = settings_date.get("add_time", 0)
            self.theme = settings_date.get("theme","Auto")
            if self.hungry_feel not in (0, 1):
                self.hungry_feel = 1
            if self.english not in (0, 1):
                self.english = 1
        except (FileNotFoundError, PermissionError, AttributeError, OSError):
            self.user_date.init_to_film()
            self.pet_date.init_to_film()
            self.terminal_date.init_to_film()
            self.settings_date.init_to_film()
            self.load()
    def save(self):
        self.user_date.update(
            day=self.day,
            money=self.money,
            name=self.name,
            pet=self.pet,
            backpack=self.backpack,
            hunt_shop_backpack=self.hunt_shop_backpack
        )
        self.pet_date.update(
            favor=self.favor,
            hungry=self.hungry,
            hungry_feel=self.hungry_feel,
            emoji=self.emoji
        )
        self.terminal_date.update(
            localhost=self.localhost,
            password=self.password,
            root_next=self.root_next
        )
        self.settings_date.update(
            last_state=self.last_state,
            open_mp3=self.open_mp3,
            english=self.english,
            add_time=self.add_time,
            theme=self.theme
        )
class Shop:                         #Shop       Manager
    def __init__(self,model):
        self.shop=model
        self.shop_now={}
        self.shop_name=[]
        self.shop_price=[]
    def get_price(self,shop):
        shop_price=self.shop[shop]
        return shop_price
    def fresh_shop(self):
        self.shop_now={}
        for shop_key,shop_value in self.shop.items():
            probability=randint(0,10)
            if probability<5:
                self.shop_now[shop_key]=shop_value
        return None
    
    def fresh_shop_name(self,model=False):
        self.shop_name=[]
        if model:
            for shop_name in self.shop_now.keys():
                self.shop_name.append(shop_name)
        else:
            for shop_name in self.shop.keys():
                self.shop_name.append(shop_name)
class HighShop(Shop):               #HighShop   Manager
    def __init__(self, model):
        super().__init__(model)
    def shop_list(self,all=True,cols=5):
        self.shop_now={}
        text=""
        price=0
        col=1
        for shop_key,shop_value in self.shop.items():
            if not all:
                if randint(1,10)<8:
                    continue
            try:    
                price=self.average_price(shop_value)    
                text +=f"{shop_key}:{price} . "
                if col == cols:
                    col=0
                    text+="\n"
                self.shop_now[shop_key]=price
            except TypeError:
                return "Error"
        return text
    def random_shop(self):
        key_text=""
        self.fresh_shop_name()
        randint_number=randint(0,len(self.shop_name)-1)
        key_text=self.shop_name[randint_number]
        return key_text
    def average_price(self,list_price):
        try:       
            list_price.sort()
            max_price=max(list_price)
            small_price=list_price[0]
            price=randint(small_price,max_price)-1
            return price
        except (TypeError, ValueError):
            return False
    def get_shop_now_price(self, shop):
        if shop in self.shop_now:
            return self.shop_now[shop]
        else:
            return None
class Emoji:                        #Emoji      Manager
    SAD=["(；′⌒`)","(｡•́︿•̀｡)","(╥﹏╥)","(つ﹏⊂)"]
    HAPPY=["(◕‿◕✿)","(＾▽＾)","(◠‿◠)","(✿\"▽\")/"]
    NEUTRAL=["(-_-)" ,"(￣▽￣)ゞ"]
    EXCITED=["✧٩(ˊωˋ)و✧","(ﾉ◕ヮ◕)ﾉ:･ﾟ✧","ヽ(°▽°)ノ✿"]
    @staticmethod
    def emoji_random(model):
        index=randint(1,len(model))-1
        return model[index]

class SmallCardGame:                #Card Mini  Class
    def __init__(self):
        self.play=[]
    def out(self, card_number):
        card_number = int(card_number)
        self.play.remove(card_number)        
        return True
    def have(self, number):
        self.play.sort()
        if number=={}:
            return None
        card_list=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]#11J 12Q 13K 14XW 15DW
        for sort_k,sort_v in number.items():
            if sort_v==0:
                card_list.remove(sort_k)
        random_over=randint(0,len(card_list)-1)
        v=card_list[random_over]
        number[v]-=1
        self.play.append(v)
        return number
class Card:                         #Card Func  Class

    def __init__(self):
        self.last=0
        self.choice = [GUI.EXIT,GUI.PLAY_CARD,GUI.PASS]
        self.sort={1:4,2:4,3:4,4:4,5:4,6:4,7:4,8:4,9:4,10:4,11:4,12:4,13:4,14:1,15:1}
        self.playMY=SmallCardGame()
        self.playAI=SmallCardGame()

    def ai_say(self):    #Find the smallest valid card in AI"s hand
        ai_t_card=[]
        for out_card in self.playAI.play:
            if out_card>self.last:
                ai_t_card.append(out_card)
        if not ai_t_card:
            self.last = 0
            return GUI.PASS
        return_say=min(ai_t_card)
        self.last=return_say
        self.playAI.out(return_say)
        return return_say
    def is_big(self, number):     #Bigger than last
        if self.last>number or self.last==number:
            return False
        elif self.last<number:
            return True
        return False
class CardGame:                     #Card Sys   Class

        @staticmethod
        def run(money,day):
            card = Card()
            add_money=0
            for _ in range(27):
                card.sort = card.playMY.have(card.sort)
                card.sort = card.playAI.have(card.sort)
            while True:  # run
                text,card_dict=Cal.list_text(card.playMY.play)
                game_to_do = GUI.input(f"You Play:{card.playMY.play}", card.choice, "button", "Card Game")
                if game_to_do == GUI.EXIT or not game_to_do:
                    break
                if game_to_do == GUI.PLAY_CARD:
                    me_out_card = GUI.input(f"{card.playMY.play}:", list(card_dict.keys()), "button2", "Card Game",)
                    if not me_out_card:
                        continue
                    me_out_card = int(me_out_card)
                    if card.is_big(me_out_card):
                        card.playMY.out(me_out_card)
                        card.last = me_out_card
                    else:
                        continue
                if game_to_do == GUI.PASS:
                    card.last = 0
                if not game_to_do == GUI.EXIT:
                    ai_say = card.ai_say()
                    GUI.input(f"AI:{ai_say}", "", "msg", "AI Say")

                    #If over
                if len(card.playAI.play) <= 0:
                    GUI.input("AI win", "", "msg", "Over")
                    break
                if len(card.playMY.play) <= 0:
                    GUI.input("You win", "", "msg", "Win")
                    add_money=10 * len(card.playAI.play)
                    money, day = Cal.work(money, day, 10 * len(card.playAI.play))
                    GUI.input(f"Got {add_money} Money", "", "msg", "Money")
                    break
            return money, day, add_money
class RockPaperScissors:            #RPS  Sys   Class

        @staticmethod
        def run(money,day):
            add_money=0
            while True:
                if money < 30:
                    GUI.input(CustomTxt.MONEY_NOT_ENOUGH,"","msg","")
                    break
                rock_paper_scissors = [GUI.ROCK,GUI.PAPER,GUI.SCISSORS]
                rock_paper_scissors_dict = {GUI.ROCK: 0, GUI.PAPER: 1, GUI.SCISSORS: 2}
                rock_paper_scissors_dict_reverse={0:GUI.ROCK, 1:GUI.PAPER, 2:GUI.SCISSORS}
                game_do_to = GUI.input("You Play:", rock_paper_scissors, "button", title="AI Rock-Paper-Scissors")
                if not game_do_to:
                    break
                game_do_to=rock_paper_scissors_dict.get(game_do_to)
                probability=randint(1,10)
                if probability>3:
                    ai_say=(game_do_to+1)%3 #AI WIN
                else:
                    ai_say=(game_do_to+2)%3 #USER WIN
                over=(game_do_to-ai_say)%3
                if over==1:#you win
                    GUI.input(f"AI Say: {rock_paper_scissors_dict_reverse[ai_say]} You win", "", "msg", "Win")
                    money,day=Cal.work(money,day,30)
                    add_money=30
                    GUI.input("Got 30 money","","msg","Money")
                if over==2:#AI win
                    GUI.input(f"AI Say: {rock_paper_scissors_dict_reverse[ai_say]} AI win", "", "msg", "Game")
                    money,day,check=Cal.buy(money,day,30)
                    add_money=-30
                    GUI.input("Lost 30 money","","msg","Money")
                if over==0:#==
                    add_money=0
                    GUI.input(f"AI Say: {rock_paper_scissors_dict_reverse[ai_say]} It is a draw", "", "msg", "Game")
            return money,day,add_money
class DigitalBomb:                  #Bomb Sys   Class

    @staticmethod
    def run(money, day):
        lower = 0
        upper = 100
        over=randint(lower,upper)
        money_last=money
        money_over=0
        while True:
            if lower + 1 >= upper - 1:
                GUI.input(f"Bomb is {over}", "", "msg", "Bomb")
                money, day = Cal.work(money, day, money_over)
                break
            number=GUI.input(f"{lower}-{upper}", "","integer",title="Bomb", integer_lower=lower+1, integer_upper=upper-1)
            if not number:
                break
            try:
                if over==number:
                    money,day=Cal.work(money,day,money_over)
                    break
                elif over>number:
                    lower=number
                elif over<number:
                    upper=number
                money_over=money_over+10
            except (TypeError,ValueError):
                GUI.input("!", "", "msg", "Error")
                continue
        add_money=money-money_last
        GUI.input(f"Got {add_money} money","","msg","Money")
        return money,day,add_money
class AI:                           #Chat Mini  Class
    def __init__(self):
        self.AI_chat = None
        self.date = JsonSaveAndRead(GamePaths.AI_PATH, GameDict.AI)
        config = self.date.read_all()
        self.model = config.get("MODEL", "")
        self.last = config.get("LAST", {})
        self.api_key = config.get("APIKEY", "")
        self.url = config.get("URL", "")
        self.name = config.get("NAME", "")

    def change_set(self,model="",apikey="",url="",name=""):
            self.date.update(
                APIKEY=apikey,
                URL=url,
                MODEL=model,
                NAME=name)
    def init(self):
        try:
            self.AI_chat = OpenAI(
                            api_key=self.api_key,
                            base_url=self.url       )
        except OpenAIError:
            return CustomTxt.AI_OPENAI_ERROR
        return None

    def chat(self,ask):
        try:
            answer_ = self.AI_chat.chat.completions.create(
                    model=self.model,
                    messages=[
                {"role": "system", "content": f"""You are the user"s good friend. Your name is {self.name}. 
                You are chatting with them. Keep answers concise. Context: {list(self.last.keys())}"""},
                {"role": "user", "content": ask}])
        except OpenAIError:
            GUI.input("Network request failed","","msg","")
            return CustomTxt.AI_WIFI_ERROR
        answer=answer_.choices[0].message.content
        self.last[f"USER:{ask}"]=TimeCal.get_year_to_day()
        self.last[f"AI:{answer}"]=TimeCal.get_year_to_day()
        self.date.update(LAST=self.last)
        return answer

    def auto_remove(self, index=0):
        if not index:
            to_del=[]
            day_max=5
            number_max=30
            for key,value in self.last.items():
                gap=TimeCal.time_to_now_gap(value)
                if gap >= day_max :
                    to_del.append(key)
            number=number_max
            for key in reversed(self.last):
                number=number-1
                if number <= 0:
                    to_del.append(key)
            for key in set(to_del):
                del self.last[key]
            self.date.update(LAST=self.last)
        else:
            number = 1
            for text in list(self.last.keys()):
                if number == index:
                    del self.last[text]
                    self.date.update(LAST=self.last)
                    return None
                number += 1
            self.date.update(LAST=self.last)
class AIChat:                       #Chat Sys   Class
    def __init__(self):
        self._run=True
        self.ask="Hello"
        self.answer="< Hello >"
        self.AI_chat=AI()
        self.check=self.AI_chat.init()
        self.txt=TxtSaveAndRead(GamePaths.TXT_PATH)
    def run(self):
        if self.check==CustomTxt.AI_OPENAI_ERROR:
            GUI.input("AI is not configured yet","","msg","Error")
            return CustomTxt.AI_OPENAI_ERROR
        while self._run:
            self.ask=GUI.input("Chat","","enter","AI Pet")
            if not self.ask:
                self._run=False
                continue
            self.answer=self.AI_chat.chat(self.ask)
            GUI.input(f"{self.AI_chat.name}:\n{self.answer}","","msg","Chat",english=True)
        self.AI_chat.auto_remove()
        self.txt.add_save(CustomTxt.AI_AUTO_REMOVE)
        return None
class Game:                         #Game Func  Class

    @staticmethod
    def digital_bomb_run(money,day):
        money,day,add_money=DigitalBomb.run(money,day)
        return money,day,add_money

    @staticmethod
    def card_run(money,day):
        money,day,add_money=CardGame.run(money,day)
        return money,day,add_money

    @staticmethod
    def rock_paper_scissors_run(money,day):
        money,day,add_money=RockPaperScissors.run(money,day)
        return money,day,add_money

    @staticmethod
    def ai_chat_run():
        ai_chat_go=AIChat()
        check=ai_chat_go.run()
        if check==CustomTxt.AI_OPENAI_ERROR:
            return check
        return None

class UserWindow(QWidget):          #User       Window
    def __init__(self):
        super().__init__()
        self.setObjectName("mainWindow")
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window)
        #Instantiate
        self.date_json = JsonSaveAndRead(GamePaths.USER_PATH,GameDict.USER)
        self.pet_json = JsonSaveAndRead(GamePaths.PET_PATH,GameDict.PET)
        self.terminal_json = JsonSaveAndRead(GamePaths.TERMINAL_PATH,GameDict.TERMINAL)
        self.AI_json = JsonSaveAndRead(GamePaths.AI_PATH,GameDict.AI)
        self.settings_json = JsonSaveAndRead(GamePaths.SETTINGS_PATH,GameDict.SETTINGS)
        self.txt = TxtSaveAndRead(GamePaths.TXT_PATH)
        self.state = GameState(self.date_json,self.pet_json,self.terminal_json,self.settings_json)
        self.shop = HighShop(ShopDict.FOOD_SHOP)
        self.hunt_shop = HighShop(ShopDict.MONEY_SHOP)
        self.info_label = QLabel()
        self.info_label.setObjectName("infoLabel") 
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        #Game load
        self.state.load()
        GUI.set_USE_EN(self.state.english)
        self.USE_EN=self.state.english
        #Buttons
        self._create_buttons()
        self.update_button()
        #Window QSS timer
        self.QSS_timer = QTimer(self)
        self.QSS_timer.timeout.connect(self.update_QSS)
        self.QSS_timer.start(15 * 60 * 1000)

        #Pet window refresh timer
        self.hungry_timer = QTimer(self)
        self.hungry_timer.timeout.connect(self.update_display)
        self.hungry_timer.start(2000)

        #init window
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        self._container = QWidget(self)
        self._container.setObjectName("mainContainer")
        outer.addWidget(self._container)
        self.setLayout(outer)

        self._inner = QVBoxLayout(self._container)
        self._inner.setContentsMargins(0, 0, 0, 0)
        self._inner.setSpacing(0)

        self._title_bar = TitleBar(self, "")
        self._inner.addWidget(self._title_bar)
        self._inner.addWidget(self.info_label)

        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(10, 10, 10, 10)
        btn_layout.addWidget(self.btn_street)
        btn_layout.addWidget(self.btn_digital_bomb)
        btn_layout.addWidget(self.btn_card)
        btn_layout.addWidget(self.btn_rps)
        btn_layout.addWidget(self.btn_hunt_shop)
        btn_layout.addWidget(self.btn_chat)
        btn_layout.addWidget(self.btn_bag)
        btn_layout.addWidget(self.btn_settings)
        btn_layout.addWidget(self.btn_exit)
        self._inner.addLayout(btn_layout)

        #Connect signals and slots
        self.btn_street.clicked.connect(self.on_street)
        self.btn_bag.clicked.connect(self.on_backpack)
        self.btn_digital_bomb.clicked.connect(self.on_digital_bomb)
        self.btn_settings.clicked.connect(self.on_settings)
        self.btn_card.clicked.connect(self.on_card)
        self.btn_rps.clicked.connect(self.on_rps)
        self.btn_exit.clicked.connect(self.on_exit)
        self.btn_chat.clicked.connect(self.on_chat)
        self.btn_hunt_shop.clicked.connect(self.on_hunt_shop)

        self.update_QSS()
        self.resize(700, 300)
        self.init_game()
        self.update_display()

        self.pet = SimplePet(self)
        QTimer.singleShot(200, self._adjust_pet_position)
        
        QTimer.singleShot(500, self.music_on_and_pet_png_check)
    def _create_buttons(self):
        self.btn_street = QPushButton()
        self.btn_bag = QPushButton()
        self.btn_digital_bomb = QPushButton()
        self.btn_settings = QPushButton()
        self.btn_card = QPushButton()
        self.btn_rps = QPushButton()
        self.btn_exit = QPushButton()
        self.btn_chat = QPushButton()
        self.btn_hunt_shop = QPushButton()
    def _adjust_pet_position(self):
        if hasattr(self, "pet"):
            self.pet.move(
                self.x() + self.width() - self.pet.width() + 50,
                self.y() + self.height() - self.pet.height() - 50)
            self.pet.show()

    def update_QSS(self):
        """
        00-05 Midnight 05-10 Azure 10-15 Daybreak
        15-20 GoldenHour 20-24 Nebula
        """
        if self.state.theme==GUI.NEBULA:
            time=5
        elif self.state.theme==GUI.GOLDEN_HOUR:
            time=4
        elif self.state.theme==GUI.DAYBREAK:
            time=3
        elif self.state.theme==GUI.AZURE:
            time=2
        elif self.state.theme==GUI.MIDNIGHT:
            time=1
        else :
            time=TimeCal.get_color_index(self.state.add_time)

        if time == 5:
            label_model=GUI.MODEL_PURPLE_LABEL
            model=GUI.MODEL_PURPLE
        elif time == 4:
            label_model=GUI.MODEL_ORANGE_LABEL
            model=GUI.MODEL_ORANGE
        elif time == 3:
            label_model=GUI.MODEL_LIGHT_LABEL
            model=GUI.MODEL_LIGHT
        elif time == 2:
            label_model=GUI.MODEL_SKY_LABEL
            model=GUI.MODEL_SKY
        elif time == 1:
            label_model=GUI.MODEL_DARK_LABEL
            model=GUI.MODEL_DARK

        title_time=TimeCal.now_time_1am_or_2pm(self.state.add_time)
        if title_time==1:
            title=CustomTxt.TITLE_SOL
        else:
            title=CustomTxt.TITLE_LUNA

        theme_bg = {
            1: ("#1e1e1e", "#3a3a3a"),
            2: ("#f5fbff", "#90caf9"),
            3: ("#fffdf7", "#e8d5a8"),
            4: ("#fffaf3", "#ffb74d"),
            5: ("#fdf7ff", "#ce93d8"),
        }
        bg, bd = theme_bg.get(time, ("#fffdf7", "#e8d5a8"))
        container_qss = f"""
            #mainWindow {{
                background: transparent;
            }}
            #mainContainer, #dialogContainer {{
                background-color: {bg};
                border-radius: 12px;
                border: 1px solid {bd};
            }}
            #customTitleBar {{
                background: transparent;
            }}
            #petWindow, #petWindow QWidget {{
                background: transparent;
            }}
        """
        self.setWindowTitle(title)
        QApplication.instance().setStyleSheet(label_model + model + container_qss)
    def update_button(self):
        self.btn_street.setText(Translate.translate_GUI("Street", self.USE_EN))
        self.btn_bag.setText(Translate.translate_GUI("Backpack", self.USE_EN))
        self.btn_digital_bomb.setText(Translate.translate_GUI("Number Bomb", self.USE_EN))
        self.btn_settings.setText(Translate.translate_GUI("Settings", self.USE_EN))
        self.btn_card.setText(Translate.translate_GUI("Single Card", self.USE_EN))
        self.btn_rps.setText(Translate.translate_GUI("Rock-Paper-Scissors", self.USE_EN))
        self.btn_exit.setText(Translate.translate_GUI("Exit", self.USE_EN))
        self.btn_chat.setText(Translate.translate_GUI("AI Chat", self.USE_EN))
        self.btn_hunt_shop.setText(Translate.translate_GUI("Hunt Shop", self.USE_EN))
    def update_display(self):
        self.hungry_cal()
        T = lambda s: Translate.translate_GUI(s, self.USE_EN)
        def fmt(data):
            parts = [f"{T(k)}*{v}." for k, v in data.items() if v]
            return "".join(parts) if parts else T("empty")

        text_backpack = fmt(self.state.backpack)
        text_hunt_backpack = fmt(self.state.hunt_shop_backpack)
        text = (
            f"{T("Name")}: {self.state.name}\n"
            f"{T("Pet")}: {self.state.pet}\n"
            f"{T("Emoji")}: {self.state.emoji}\n"
            f"{T("Hungry")}: {self.state.hungry}%\n"
            f"{T("Money")}: {self.state.money}\n"
            f"{T("Day")}: {self.state.day}\n"
            f"{T("Favor")}: {self.state.favor}\n"
            f"{T("Backpack")}: {text_backpack}\n"
            f"{T("HuntBackpack")}: {text_hunt_backpack}"
        )
        self.info_label.setText(text)

    def init_game(self):
        self.state.load()
        if not self.state.name.strip() and not self.state.pet.strip():
            self.first_time()
        self.txt.add_save(CustomTxt.OPEN_GAME)
        GUI.input("\tHello\n\tAnything fun today?", "", "msg", VersionCal.VERSION)
    def music_on_and_pet_png_check(self):
        #Music
        found_mp3=1
        if self.state.open_mp3==1:
            check=Music.play_mp3_loop(GamePaths.MUSIC_PATH)
            if check==CustomTxt.MUSIC_ERROR:
                found_mp3=0
                self.txt.add_save(check,error=True)
        elif self.state.open_mp3==2:
            Music.play_random_music_loop()
        else:
            pass
        #Pet Png
        found_png=1
        if not self.pet.use_png:
            found_png=0
        #Error
        text=""
        if not found_mp3:
            text=f"{text}{CustomTxt.MP3_ERROR}||"
        if not found_png:
            text=f"{text}{CustomTxt.PET_PNG_ERROR}||"
        if text:
            text=f"{text}Sorry|OK"
            GUI.input(text,"","text","Error")
    def on_street(self):
        running=True
        while running:
            if randint(1,7)>2 :
                found_text = self.hunt_shop.random_shop()
                found_choice=GUI.input(f"Found {found_text} keep?",GUI.STREET_FOUND,"button",
                                "Street")
                if found_choice==GUI.YES:
                    if found_text and found_text in self.state.hunt_shop_backpack:
                        GUI.input(found_text, "", "msg", "-")
                        self.state.hunt_shop_backpack[found_text] += 1
                elif found_choice==GUI.NO:
                    pass
                elif found_choice==GUI.BACK or not found_choice:
                    running=False
                    continue

            text=self.shop.shop_list(all=False)
            self.shop.fresh_shop_name(model=True)
            choice = GUI.input(f"Passing by a shop menu:{self.shop.shop_name}. Stay?",
                                GUI.STREET_IN, "button2", "Street")
            if choice == GUI.NO or not choice:
                running=False
                continue
            elif choice == GUI.NEXT:
                continue
            elif choice == GUI.YES:
                running_buy=True
                while running_buy:
                    buy_choice = GUI.input(f"Buy:{text}:", self.shop.shop_name,
                                            "button2", "Street",button_2_cols=5)
                    if not buy_choice:
                        running_buy=False
                        continue
                    elif buy_choice not in self.shop.shop_name:
                        GUI.input("!", "", "msg", "Error")
                        continue
                    buy_number=GUI.input(f"Buy quantity:","","integer","NUMBER",integer_lower=1,integer_upper=1000000)
                    if not buy_number:
                        running_buy=False
                        continue
                    price=self.shop.get_shop_now_price(buy_choice)
                    self.state.money, self.state.day, check = Cal.buy(
                        self.state.money, self.state.day, 
                        price*buy_number
                    )
                    if check:
                        GUI.input(f"{buy_number} {buy_choice}", "", "msg", "Street")
                        for _ in range(0,buy_number):
                            self.state.backpack[buy_choice]+=1
                        self.txt.add_save(f"{GUI.BUY} {buy_number} {buy_choice}")
                    else:
                        GUI.input(CustomTxt.MONEY_NOT_ENOUGH, "", "msg", "Street")
        self.state.save()
        self.update_display()
    def on_backpack(self):
        while True:
            if Cal._is_empty(self.state.backpack):
                GUI.input(CustomTxt.BACKPACK_EMPTY, "", "msg", "Backpack")
                break
            text=Cal.dict_text(self.state.backpack)
            choice = GUI.input(text, GUI.BAG, "button", "Backpack")
            if choice == GUI.BACK:
                break
            if choice == GUI.EAT:
                eatable = [k for k, v in self.state.backpack.items() if v > 0]
                if not eatable:
                    GUI.input(CustomTxt.BACKPACK_EMPTY, "", "msg", "Backpack")
                    continue
                eat_choice = GUI.input(f"{text}Eat:\n", eatable, "button", "Backpack")
                if not eat_choice or eat_choice not in eatable:
                    continue
                max_n = self.state.backpack[eat_choice]
                number = GUI.input("Eat quantity", "", "integer", "Eat",
                                   integer_lower=1, integer_upper=max_n)
                if not number:
                    continue
                for _ in range(0,number):
                    self.state.hungry=self.state.hungry-35
                    self.state.backpack[eat_choice]-=1
                    self.state.favor += 1
                GUI.input(f"Eat {number} {eat_choice}", "", "msg", "Backpack")
                self.txt.add_save(f"{GUI.EAT} {eat_choice}*{number}")
        self.state.save()
        self.update_display()
    def on_digital_bomb(self):
        
        self.state.money, self.state.day,add_money = Game.digital_bomb_run(
            self.state.money, self.state.day
        )
        self.txt.add_save(f"{CustomTxt.PLAY} Digital_bomb {add_money}")
        self.state.save()
        self.update_display()
    def on_settings(self):
        while True:
            choice = GUI.input("Enjoy", GUI.SET_UP, "button", "Setting")
            if choice == GUI.ANNOUNCEMENT:
                self.look_announcement()
            elif choice == GUI.TERMINAL:
                self.open_terminal()
            elif choice == GUI.BACK or not choice:
                break
            elif choice == GUI.THEME:
                self.ask_theme(force=False)
            elif choice == GUI.CHECK_FOR_UPDATES:
                self.check_for_updates()

            elif choice == GUI.SEE_MORE:
                while True:
                    more_choice = GUI.input("Enjoy", GUI.SET_UP_MORE, "button", "More")
                    if more_choice==GUI.BACK or not more_choice:
                        break
                    elif more_choice == GUI.MUSIC_SETTINGS:
                        self.set_music()
                    elif more_choice == GUI.RESET:
                        self.in_reset()
                    elif more_choice == GUI.AI_MEMORY:
                        self.AI_memory()
                    elif more_choice == GUI.VIEW_LOG:
                        self.view_log()
                    elif more_choice == GUI.AI_SETTINGS:
                        self.set_AI()
                    elif more_choice == GUI.VISIT_GITHUB:
                        url_yn=GUI.input("Visit Github?","","yn",CustomTxt.GAME_NAME_SIMPLE)
                        if url_yn:
                            open_new_tab(CustomTxt.URL)    
                    elif more_choice == GUI.SHOW_HIDE_PET:
                        self.hide_show_pet()
                    elif more_choice == GUI.TIMEZONE:
                        self.ask_time_zone(force=False)
                    elif more_choice == GUI.LANGUAGES:
                        self.ask_languages(force=False)
        self.state.save()
        self.update_display()
    def hide_show_pet(self):
        if self.pet.isVisible():
            self.pet.hide()
        else:
            self.pet.show()
    def set_AI(self):
            ai_chat_choice=GUI.input("\tSet:",GUI.SET_UP_AI,"button","AI Setting")
            ai_setting=AI()
            if ai_chat_choice==GUI.NAME:
                if ai_chat_choice:
                    name_new=GUI.input("\tAI Pet","","enter","new-AI-NAME")
                    ai_setting.change_set(ai_setting.model,ai_setting.api_key,ai_setting.url,name_new)
            elif ai_chat_choice==GUI.API_KEY:
                if ai_chat_choice:
                    apikey_new=GUI.input("\tAI Pet","","enter","new-AI-APIKEY")
                    ai_setting.change_set(ai_setting.model,apikey_new,ai_setting.url,ai_setting.name)
            elif ai_chat_choice==GUI.URL:
                if ai_chat_choice:
                    url_new=GUI.input("\tAI Pet","","enter","new-AI-URL")
                    ai_setting.change_set(ai_setting.model,ai_setting.api_key,url_new,ai_setting.name)
            elif ai_chat_choice==GUI.MODEL:
                if ai_chat_choice:
                    model_new=GUI.input("\tAI Pet","","enter","new-AI-MODEL")
                    ai_setting.change_set(model_new,ai_setting.api_key,ai_setting.url,ai_setting.name)
            if ai_chat_choice:
                self.txt.add_save(f"{CustomTxt.SETTING_AI} {ai_chat_choice}")
    def view_log(self):
        GUI.input(self.txt.read(),"","text","Log",english=True)
    def AI_memory(self):
        text=""
        number=1
        ai_chat_recall=AI()
        last_json = self.AI_json.read_from_file("LAST") or {}
        if not isinstance(last_json, dict):
            last_json = {}
        for string in last_json.keys():
            text += f"{number} {string}\n"
            number=number+1
        index = GUI.input(text, "Del", "integer", "AI", 
            integer_lower=0, integer_upper=30)
        if index:
            ai_chat_recall.auto_remove(index)
    def set_music(self):
        choice_music=GUI.input("Use?",GUI.SET_UP_MUSIC,"button","Music")
        if choice_music==GUI.NONE:
            self.state.open_mp3 = 0
            Music.easy_stop()
        elif choice_music==GUI.MP3:
            self.state.open_mp3 = 1
            Music.easy_stop()
            Music.play_mp3_loop(GamePaths.MUSIC_PATH)
        elif choice_music==GUI.RANDOM_MUSIC:
            self.state.open_mp3 = 2
            Music.easy_stop()
            Music.play_random_music_loop()
        self.txt.add_save(CustomTxt.SETTING_MUSIC)   
    def in_reset(self):
        confirm = GUI.input("Reset!", "", "yn", "!!!!!!!!!!!!!!!!")
        if confirm:
            self.txt.init_file()
            self.date_json.init_to_film()
            self.pet_json.init_to_film()
            self.first_time()
            self.txt.add_save(CustomTxt.OPEN_GAME)
            GUI.input("\tReset complete", "", "msg", "Game")
    def check_for_updates(self):
        check, tag = VersionCal.check_update()
        if check=="ERROR":
            GUI.input(CustomTxt.UPDATE_WIFI_ERROR,"","msg","Tag")
            self.txt.add_save(CustomTxt.UPDATE_WIFI_ERROR,error=True)
        if check:
            check_Github = GUI.input(
                f"New version available:{tag}"
                f"Your version:{VersionCal.VERSION}"
                "Open GitHub to download ?",
                "","yn","Tag")
            if check_Github:
                open_new_tab(CustomTxt.URL)
        else:
            GUI.input(
                "You are up to date."
                f"Current version:{VersionCal.VERSION}",
                "","msg","Tag")
    def open_terminal(self):
        terminal = Terminal(self,self.txt,self.state)
        terminal.exec()
    def look_announcement(self):
        if self.USE_EN:
            GUI.input("", CustomTxt.ANNOUNCEMENT, "text", "Announcement",english=True)
        else:
            GUI.input("", CustomTxt.ANNOUNCEMENT_CHINESE,"text","CH")
    def on_card(self):
        self.state.money, self.state.day,add_money = Game.card_run(
            self.state.money, self.state.day
        )
        self.txt.add_save(f"{CustomTxt.PLAY} Card_game {add_money}")
        self.update_display()
    def on_rps(self):
        self.state.money, self.state.day ,add_money= Game.rock_paper_scissors_run(
            self.state.money, self.state.day
        )
        self.txt.add_save(f"{CustomTxt.PLAY} Rock_paper_scissors {0+add_money}")
        self.update_display()
    def hungry_cal(self):
        hungry_minus=0
        emoji_model=Emoji.HAPPY
        if self.state.hungry_feel:
            if 100-self.state.hungry >= 100:
                hungry_minus=3
                emoji_model=Emoji.EXCITED
            elif 100-self.state.hungry<=10:
                hungry_minus=0
                emoji_model=Emoji.SAD
            elif 100-self.state.hungry<=60:
                hungry_minus=1
                emoji_model=Emoji.NEUTRAL
            elif 100-self.state.hungry<=100:
                hungry_minus=2
                emoji_model=Emoji.HAPPY
        self.state.hungry=self.state.hungry+hungry_minus
        self.state.emoji=Emoji.emoji_random(emoji_model)
        return None
    def on_chat(self):
        self.state.save()
        check=Game.ai_chat_run()
        if check==CustomTxt.AI_OPENAI_ERROR:
            self.txt.add_save(CustomTxt.AI_OPENAI_ERROR,error=True)
    def on_hunt_shop(self):
        running=True
        text=self.hunt_shop.shop_list()
        self.hunt_shop.fresh_shop_name()
        while running:
            text_backpack=Cal.dict_text(self.state.hunt_shop_backpack)
            choice=GUI.input(f"Money:{self.state.money}\nBackpack:{text_backpack}",GUI.MONEY_SHOP,"button",
                             "Hunt-Shop")
            if choice==GUI.BUY:
                running_buy=True
                while running_buy:
                    buy_choice=GUI.input(f"Money:{self.state.money}\nShop:\n{text}",self.hunt_shop.shop_name
                                ,"button2","Hunt-Shop",button_2_cols=5)
                    if not buy_choice:
                        running_buy=False
                        continue
                    if buy_choice not in self.hunt_shop.shop_name:
                        GUI.input("!", "", "msg","Error")
                        continue
                    self.state.money, self.state.day, check = Cal.buy(
                        self.state.money, self.state.day, 
                        self.hunt_shop.get_shop_now_price(buy_choice)
                    )
                    if check:
                        GUI.input(buy_choice, "", "msg", "Hunt-Shop")
                        self.state.hunt_shop_backpack[buy_choice]+=1
                        self.txt.add_save(f"{GUI.BUY} {buy_choice}")
                    else:
                        GUI.input(CustomTxt.MONEY_NOT_ENOUGH, "", "msg", "Hunt-Shop")
            elif choice==GUI.BACK or not choice:
                running=False
                continue
            elif choice==GUI.SELL:
                if Cal._is_empty(self.state.hunt_shop_backpack):
                    GUI.input(CustomTxt.BACKPACK_EMPTY, "", "msg", "Hunt-Shop")
                    continue
                sellable = [k for k, v in self.state.hunt_shop_backpack.items() if v > 0]
                if not sellable:
                    GUI.input(CustomTxt.BACKPACK_EMPTY, "", "msg", "Hunt-Shop")
                    continue
                sell_choice = GUI.input(f"Backpack:{text_backpack}\nPrice:\n{text}",
                                        sellable, "button2", "Hunt-Shop",button_2_cols=5)
                if not sell_choice or sell_choice not in sellable:
                    continue
                self.state.money, self.state.day = Cal.work(
                    self.state.money, self.state.day, 
                    self.hunt_shop.get_shop_now_price(sell_choice)
                )
                GUI.input(sell_choice, "", "msg", "Hunt-Shop")
                self.state.hunt_shop_backpack[sell_choice]-=1
                self.txt.add_save(f"{GUI.SELL} {sell_choice}")
            elif choice==GUI.SELL_ALL:
                if Cal._is_empty(self.state.hunt_shop_backpack):
                    GUI.input(CustomTxt.BACKPACK_EMPTY, "", "msg", "Hunt-Shop")
                    continue
                total_money = 0
                for item, count in self.state.hunt_shop_backpack.items():
                    if count > 0:
                        total_money += self.hunt_shop.get_shop_now_price(item) * count
                self.state.money, self.state.day = Cal.work(
                    self.state.money, self.state.day, total_money
                )
                GUI.input(f"{total_money} Money", "", "msg", "Hunt-Shop")
                self.txt.add_save(f"{GUI.SELL} {total_money}")
                self.state.hunt_shop_backpack = GameDict.HUNT_SHOP.copy()
        self.state.save()
    def on_exit(self):
        self.close()
    def closeEvent(self, event):
        self.state.last_state = TimeCal.now_time()[1]
        self.state.save()
        self.txt.add_save(CustomTxt.OVER_GAME)
        if hasattr(self, "pet"):
            self.pet.close()
        Music.easy_stop()
        event.accept()

    def first_time(self):
        #Languages
        self.ask_languages()
        #Time Zone
        self.ask_time_zone()
        #User Name
        self.ask_user_name()
        #Pet Name
        self.ask_pet_name()
        #Theme
        self.ask_theme()
        #Save 
        self.state.save()
    def ask_languages(self,force=True):
        while True:
            choice_languages=GUI.input("Languages:",GUI.SET_UP_LANGUAGES,"button","LANGUAGES")
            if choice_languages==GUI.CHINESE:
                self.state.english=0
                self.USE_EN=0
                GUI.set_USE_EN(0)
                self.update_button()
                break
            elif choice_languages==GUI.ENGLISH:
                self.state.english=1
                self.USE_EN=1
                GUI.set_USE_EN(1)
                self.update_button()
                break
            elif not force:
                break
    def ask_time_zone(self,force=True):
        while True:
            add_time=GUI.input("Time Zone:","","integer","Time"
                            ,integer_lower=-12,integer_upper=12,integer_start=0)
            if not add_time is False :
                self.state.add_time=add_time
                self.update_QSS()
                break
            elif not force:
                break
    def ask_user_name(self,force=True):
        while True:
            name = GUI.input("Name?", "", "enter", "Terra")
            name=name.strip()
            if name:
                self.state.name = name
                break
            elif not force:
                break
    def ask_pet_name(self,force=True):
        while True:
            pet_name = GUI.input("PetName?", "", "enter", "Terra")
            pet_name=pet_name.strip()
            if pet_name:
                self.state.pet = pet_name
                break
            elif not force:
                break
    def ask_theme(self,force=True):
        while True:
            theme=GUI.input("Theme",GUI.SET_UP_THEME,"button","Theme")
            if theme:
                self.state.theme=theme
                self.update_QSS()
                break
            if not force:
                break
    def setWindowTitle(self, title):
        super().setWindowTitle(title)
        tb = getattr(self, "_title_bar", None)
        if tb is not None:
            tb.setTitle(title)
class Terminal(QDialog):            #Terminal   Window
    def __init__(self, parent=None, txt=None, state=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window | Qt.WindowType.WindowMinimizeButtonHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self._outer = QVBoxLayout(self)
        self._outer.setContentsMargins(0, 0, 0, 0)
        self._outer.setSpacing(0)

        self._container = QWidget(self)
        self._container.setObjectName("terminalContainer")
        self._outer.addWidget(self._container)

        self._inner = QVBoxLayout(self._container)
        self._inner.setContentsMargins(0, 0, 0, 0)
        self._inner.setSpacing(0)

        self._title_bar = TitleBar(self, "Sol-Terra-Luna-Shell")
        self._inner.addWidget(self._title_bar)

        
        self.state = state
        self.txt = txt
        self.root = 0
        if self.state.root_next == 1:
            self.root = 1
        self.P1 = f"[User@STL]$:"
        self.update_P1()
        self.history = []
        self.history_index = None
        self.current_input = ""
        self.setWindowTitle("Sol-Terra-Luna-Shell")
        self.resize(600, 400)

        self.setStyleSheet("""
            #terminalContainer {
                background-color: #000000;
                border-radius: 12px;
                border: 1px solid #00ff00;
            }
            #terminalContainer #customTitleBar {
                background-color: #000000;
                border-top-left-radius: 12px;
                border-top-right-radius: 12px;
                border-bottom-left-radius: 0;
                border-bottom-right-radius: 0;
            }
            #terminalContainer #customTitleLabel {
                background: transparent;
                color: #00ff00;
                font-weight: bold;
            }
            #terminalContainer QPlainTextEdit {
                background-color: #0a0a0a;
                color: #00ff00;
                border: none;
                border-top-left-radius: 0;
                border-top-right-radius: 0;
                border-bottom-left-radius: 12px;
                border-bottom-right-radius: 12px;
                font-family: "Courier New";
                font-size: 14px;
            }
        """)
        self.output_area = QPlainTextEdit()
        self.output_area.installEventFilter(self)
        self.output_area.viewport().installEventFilter(self)
        self.output_area.setUndoRedoEnabled(False)
        self._inner.addWidget(self.output_area)

        self.output_area.insertPlainText(f"You Can Enter \"help\"\n")
        self.output_area.insertPlainText(self.P1)
        self.prompt_pos = self.output_area.textCursor().position()
        self.output_area.setTextInteractionFlags(Qt.TextInteractionFlag.TextEditorInteraction)
        self.output_area.moveCursor(QTextCursor.MoveOperation.End)
        self.output_area.setFocus()

    def setWindowTitle(self, title):
        super().setWindowTitle(title)
        tb = getattr(self, "_title_bar", None)
        if tb is not None:
            tb.setTitle(title)
    def eventFilter(self, obj, event):
        if obj == self.output_area.viewport():
            if event.type() in (QEvent.Type.MouseButtonPress, QEvent.Type.MouseButtonRelease,
                                QEvent.Type.MouseButtonDblClick, QEvent.Type.MouseMove):
                return True
            if event.type() == QEvent.Type.Wheel:
                return True
            if event.type() == QEvent.Type.ContextMenu:
                return True
            return super().eventFilter(obj, event)

        if obj == self.output_area:
            if event.type() == QEvent.Type.KeyPress:
                key = event.key()
                modifiers = event.modifiers()

                if key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                    self.execute_current_line()
                    return True
                if key == Qt.Key.Key_Up and modifiers == Qt.KeyboardModifier.NoModifier:
                    self.handle_up_key()
                    return True
                if key == Qt.Key.Key_Down and modifiers == Qt.KeyboardModifier.NoModifier:
                    self.handle_down_key()
                    return True
                if modifiers & (Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.AltModifier | Qt.KeyboardModifier.MetaModifier):
                    return True

                if key in (Qt.Key.Key_PageUp, Qt.Key.Key_PageDown, Qt.Key.Key_Home, Qt.Key.Key_End,
                           Qt.Key.Key_Left, Qt.Key.Key_Right, Qt.Key.Key_Up, Qt.Key.Key_Down):
                    cursor = self.output_area.textCursor()
                    pos = cursor.position()
                    if key == Qt.Key.Key_Left and pos > self.prompt_pos:
                        return False
                    elif key == Qt.Key.Key_Right and pos >= self.prompt_pos:
                        return False
                    else:
                        return True

                if key == Qt.Key.Key_Backspace:
                    cursor = self.output_area.textCursor()
                    if cursor.position() <= self.prompt_pos:
                        return True
                if key == Qt.Key.Key_Delete:
                    cursor = self.output_area.textCursor()
                    if cursor.position() < self.prompt_pos:
                        return True
    
                if event.text() and event.text().isprintable():
                    cursor = self.output_area.textCursor()
                    if cursor.position() < self.prompt_pos:
                        return True

                return False

        return super().eventFilter(obj, event)
    def make_cursor_at_prompt(self):
        cursor = self.output_area.textCursor()
        cursor.setPosition(self.prompt_pos)
        return cursor
    def execute_current_line(self):
        cursor = self.output_area.textCursor()
        cursor.setPosition(self.prompt_pos)
        cursor.movePosition(QTextCursor.MoveOperation.EndOfBlock, QTextCursor.MoveMode.KeepAnchor)
        cmd = cursor.selectedText().strip()

        cursor.clearSelection()
        cursor.movePosition(QTextCursor.MoveOperation.EndOfBlock)
        self.output_area.setTextCursor(cursor)

        self.output_area.insertPlainText("\n")

        if cmd:
            self.run_command(cmd)
            self.history.append(cmd)

        self.history_index = None
        self.current_input = ""

        self.output_area.insertPlainText(self.P1)
        self.prompt_pos = self.output_area.textCursor().position()
        self.output_area.moveCursor(QTextCursor.MoveOperation.End)
    def show_history_command(self, cmd):
        #string --> command
        cursor = self.output_area.textCursor()
        cursor.setPosition(self.prompt_pos)
        cursor.movePosition(QTextCursor.MoveOperation.EndOfBlock, QTextCursor.MoveMode.KeepAnchor)
        cursor.removeSelectedText()
        cursor.insertText(cmd)
        cursor.movePosition(QTextCursor.MoveOperation.EndOfBlock)
        self.output_area.setTextCursor(cursor)
    def handle_up_key(self):
        if not self.history:
            return
        if self.history_index is None:
            
            cursor = self.output_area.textCursor()
            cursor.setPosition(self.prompt_pos)
            cursor.movePosition(QTextCursor.MoveOperation.EndOfBlock, QTextCursor.MoveMode.KeepAnchor)
            self.current_input = cursor.selectedText()
            
            self.history_index = len(self.history) - 1
        else:
            
            if self.history_index > 0:
                self.history_index -= 1
            else:pass
        self.show_history_command(self.history[self.history_index])
    def handle_down_key(self):
        if self.history_index is None:
            return
        if self.history_index < len(self.history) - 1:
            self.history_index += 1
            self.show_history_command(self.history[self.history_index])
        else:
            self.history_index = None
            self.show_history_command(self.current_input)
    def run_command(self,cmd): 
        if not cmd:
            self.easy_print(self.P1)
            return None
        parts = cmd.split()
        command = parts[0].capitalize()
        args = parts[1:]
        
        if command == GUI.EXIT:
            self.state.save()
            self.close()
        elif command == GUI.HELP:
            root_text = """Commands:\t
                money <number>    - View and modify money\t
                favor <number>    - View and modify favor\t
                pet-name <name>   - View and modify pet name\t
                name <name>       - View and modify player name\t
                day <day>         - View and modify day\t
                hungry <number>   - Modify or disable hunger\t
                info              - View current status\t
                su                - Switch identity\t
                password <str>    - Set password\t
                hostname <str>    - Set hostname\t
                root-next         - Toggle permanent root\t
                exit              - Exit terminal\n"""
            user_text = """Commands:\t
                money             - View money\t
                favor             - View favor\t
                pet-name          - View pet name\t
                name              - View player name\t
                day               - View day\t
                hungry            - View hunger\t
                info              - View current status\t
                su                - Switch identity\t
                hostname          - Set hostname\t
                exit              - Exit terminal\n"""
            if self.is_root():
                text=root_text
            else:
                text=user_text
            self.easy_print(text,end="")

        elif command == GUI.MONEY:
            if args:
                if self.is_root():
                    try:
                        amount = int(args[0])
                        self.state.money = amount
                        self.state.save()
                        self.easy_print(f"Money is {amount} now.")
                    except ValueError:
                        self.easy_print("Error: Please enter an integer amount.")
            else:
                self.easy_print(f"Now:{self.state.money}")
        elif command == GUI.HUNGRY:
            if args:
                if self.is_root():
                    try:
                        amount = int(args[0])
                        self.state.hungry = amount
                        self.state.save()
                        self.easy_print(f"Hungry is  {amount}% now.")
                    except ValueError:
                        self.easy_print("Error: Please enter an integer amount.")
            else:
                if self.is_root():
                    if self.state.hungry_feel:
                        self.state.hungry_feel=0
                    else:
                        self.state.hungry_feel=1
                    self.state.save()
                    self.easy_print(f"Hungry Model is {self.state.hungry_feel}(1 is on,0 is close)")
                else:
                    self.easy_print(f"Now:{self.state.hungry}%")
        elif command == GUI.FAVOR:
            if args:
                if self.is_root():
                    try:
                        value = int(args[0])
                        self.state.favor = value
                        self.state.save()
                        self.easy_print(f"favor is {value} now.")
                    except ValueError:
                        self.easy_print("Error: Please enter an integer amount.")
            else:
                self.easy_print(f"Now:{self.state.favor}")
        elif command == GUI.PET_NAME:
            if args:
                if self.is_root():
                    try:
                        amount = args[0]
                        self.state.pet = amount
                        self.state.save()
                        self.easy_print(f"Pet-Name is {amount} now.")
                    except ValueError:
                        self.easy_print("Error")
            else:
                self.easy_print(f"Now:{self.state.pet}")
        elif command == GUI.NAME:
            if args:
                if self.is_root():
                    try:
                        amount = args[0]
                        self.state.name = amount
                        self.state.save()
                        self.easy_print(f"Name is {amount} now.")
                    except ValueError:
                        self.easy_print("Error")
            else:
                self.easy_print(f"Now:{self.state.name}")
        elif command == GUI.DAY:
            if args:
                if self.is_root():
                    try:
                        value = int(args[0])
                        self.state.day= value
                        self.state.save()
                        self.easy_print(f"Day is {value} now.")
                    except ValueError:
                        self.easy_print("Error: Please enter an integer amount.")
            else:
                self.easy_print(f"Now:{self.state.day}.") 
        elif command == GUI.INFO:
            info_text_backpack=Cal.dict_text(self.state.backpack)
            info_text_hunt_backpack=Cal.dict_text(self.state.hunt_shop_backpack)
            info_text = ""
            info_text += f"Name: {self.state.name}\n"
            info_text += f"Pet: {self.state.pet}\n"
            info_text += f"Emoji: {self.state.emoji}\n"
            info_text += f"Hungry: {self.state.hungry}%\n"
            info_text += f"Money: {self.state.money}\n"
            info_text += f"Day: {self.state.day}\n"
            info_text += f"Favor: {self.state.favor}\n"
            info_text += f"Backpack: {info_text_backpack}\n"
            info_text += f"HuntBackpack: {info_text_hunt_backpack}"
            self.easy_print(info_text,end="")
        elif command == GUI.SU:
            if args:
                if not self.is_root():
                    password = args[0]
                    if password == self.state.password:
                        self.root=1
                        self.update_P1()
                    else:
                        self.easy_print("Wrong password. Use: su <password>")
            else:
                if self.is_root():
                    self.root=0
                    self.update_P1()
                elif not self.is_root():
                    if not self.state.password:
                        self.root=1
                        self.update_P1()
        elif command == GUI.PASSWORD:
            if args:
                if self.is_root():
                    password = args[0]
                    self.state.password = password
                    self.state.save()
                    self.easy_print("Password set")
            else:
                if self.is_root():
                    self.state.password = ""
                    self.state.save()
                    self.easy_print("Password removed")
        elif command == GUI.HOSTNAME:
            if args:
                hostname = args[0]
                self.state.localhost = hostname
                self.state.save()
                self.update_P1()
                self.easy_print(f"Hostname is {hostname} now.")
            else:
                self.easy_print("Please provide a hostname")
        elif command == GUI.ROOT_NEXT:
            if self.is_root():
                if self.state.root_next==0:
                    self.state.root_next=1
                    self.state.save()
                    self.easy_print("RootNext -I")
                elif self.state.root_next==1:
                    self.state.root_next=0
                    self.state.save()
                    self.easy_print("RootNext -O")
            else:
                pass
        else :
            self.easy_print(f"{cmd}: STL: Command not found")
    def update_P1(self):
        if self.is_root():
            self.P1=f"[Root@{self.state.localhost}]$ "
        else:
            self.P1=f"[{self.state.name}@{self.state.localhost}]# "
    def is_root(self):
        if self.root:
            return True
        else:
            return False
    def easy_print(self,text,end="\n"):
        self.output_area.appendPlainText(f"{text}{end}")
class SimplePet(QWidget):           #Pet        Window
    def __init__(self, main_window):
        super().__init__()
        self.use_png=True
        size_png=[80,80]
        self.main_window = main_window
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.label = QLabel(self)
        self.label.setFixedSize(size_png[0],size_png[1])
        self.setObjectName("petWindow") 
        pixmap = QPixmap(GamePaths.PET_PNG_PATH)
        if not pixmap.isNull():
            self.label.setPixmap(pixmap.scaled(size_png[0],size_png[1], Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        else:
            self.use_png=False
            self.label.setText("Pet")
        self.label.setStyleSheet("font-size: 48px; background: transparent;")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.resize(80, 80)

        self.target_pos = self.pos()
        self.step_timer = QTimer(self)
        self.step_timer.timeout.connect(self._move_step)
        self.step_timer.setInterval(30)  # 30ms Go

        self.random_timer = QTimer(self)
        self.random_timer.timeout.connect(self._set_random_target)
        self.random_timer.setInterval(3000)
        self.random_timer.start()

        self.drag_start_pos = None
        self.drag_threshold = 5

    def _set_random_target(self):
        screen = QApplication.primaryScreen().geometry()
        distance = 100
        new_x = self.x() + randint(-distance, distance)
        new_y = self.y() + randint(-distance, distance)
        max_x = screen.width() - self.width()
        max_y = screen.height() - self.height()
        new_x = max(0, min(new_x, max_x))
        new_y = max(0, min(new_y, max_y))
        self.target_pos = QPoint(new_x, new_y)
        self.step_timer.start()

    def _move_step(self):
        current = self.pos()
        delta_x = self.target_pos.x() - current.x()
        delta_y = self.target_pos.y() - current.y()
        step = 5
        if abs(delta_x) <= step:
            step_x = delta_x
        else:
            step_x = step if delta_x > 0 else -step
        if abs(delta_y) <= step:
            step_y = delta_y
        else:
            step_y = step if delta_y > 0 else -step
        self.move(current.x() + step_x, current.y() + step_y)
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_start_pos = event.globalPosition().toPoint()
            self.step_timer.stop()
            self.random_timer.stop()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton and self.drag_start_pos is not None:
            delta = event.globalPosition().toPoint() - self.drag_start_pos
            if delta.manhattanLength() > self.drag_threshold:
                self.move(self.pos() + delta)
                self.drag_start_pos = event.globalPosition().toPoint()
                event.accept()
        else:
            super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_start_pos = None
            self.random_timer.start()
            event.accept()
        else:
            super().mouseReleaseEvent(event)

    def mouseDoubleClickEvent(self, event):
        if self.main_window is not None:
            if self.main_window.isVisible():
                self.main_window.hide()
            else:
                self.main_window.show()
                self.main_window.raise_()
        event.accept()
class Terra:                        #Game       Manager
    @staticmethod
    def run(force=False):
        if __name__=="__main__" or force:
            app = QApplication(argv)
            user_window = UserWindow()
            user_window.show()
            app.exec()
            exit()

#Main
Terra.run()