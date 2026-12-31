"""Story copy with intentional line breaks and sizes in pixels on a 1080 px canvas."""

from typing import NamedTuple


class Frame(NamedTuple):
    headline: str
    size: int
    caption: str
    caption_size: int
    cue: str
    title: str = ""


COPY = {
    "en": (
        Frame(
            "UP OR\nDOWN?",
            150,
            "How does your mouse know\nwhich way you scroll?",
            60,
            "LOOK INSIDE",
            "How does your mouse know which way you scroll?",
        ),
        Frame(
            "MEET THE\nENCODER",
            118,
            "This wheel turns a tiny encoder.\nIt sends two signals, A and B.",
            58,
            "FOLLOW THE SIGNALS",
            "Meet the encoder",
        ),
        Frame(
            "A OR B?",
            148,
            "Your mouse checks which rises first.\nScroll back and the order flips.",
            54,
            "WHAT IF...",
            "Which signal rises first?",
        ),
        Frame(
            "TURN IT UP",
            106,
            "Use an encoder as a volume knob.\nWhat else could you control?",
            56,
            "TRY IT",
            "A volume knob",
        ),
        Frame(
            "TRY IT OUT",
            106,
            "Try MHHC’s encoder build online.\nNo hardware needed.",
            56,
            "MHHC SANDBOX",
            "Try the rotary encoder in the MHHC Sandbox",
        ),
        Frame(
            "MEET MHHC",
            97,
            "We’re the Malaysia Hardware Hacking\nCommunity. Ask us anything on Discord.",
            51,
            "JOIN DISCORD",
            "Malaysia Hardware Hacking Community",
        ),
    ),
    "ms": (
        Frame(
            "ATAS ATAU\nBAWAH?",
            105,
            "Bagaimana tetikus tahu\narah putaran roda tatal?",
            60,
            "LIHAT DI DALAM",
        ),
        Frame(
            "INILAH\nPENGEKOD",
            109,
            "Roda tatal memutarkan pengekod.\nIa menghantar isyarat A dan B.",
            55,
            "IKUT ISYARAT",
        ),
        Frame(
            "A ATAU B?",
            112,
            "Isyarat mana yang naik dahulu?\nTukar arah, urutannya terbalik.",
            57,
            "APA LAGI?",
        ),
        Frame(
            "KUATKAN!",
            114,
            "Pengekod boleh melaras kelantangan.\nApa lagi yang boleh anda kawal?",
            51,
            "JOM CUBA",
        ),
        Frame(
            "CUBA SENDIRI",
            84,
            "Cuba pengekod ini di laman MHHC.\nTak perlu perkakasan.",
            54,
            "KOTAK PASIR MHHC",
        ),
        Frame(
            "KAMI MHHC",
            101,
            "Komuniti Penggodaman Perkakasan Malaysia\nAda soalan? Tanya kami di Discord.",
            46,
            "SERTAI DISCORD",
        ),
    ),
    "zh": (
        Frame(
            "往上滚，\n还是往下滚？", 146, "同一个滚轮，鼠标怎么知道\n你往哪个方向滚？", 56, "拆开看看"
        ),
        Frame(
            "滚轮旁边的\n旋转编码器",
            110,
            "滚轮带动旁边的小编码器。\n它会发出 A 和 B 两路信号。",
            56,
            "看看信号",
        ),
        Frame(
            "A 和 B 谁先升高？",
            124,
            "鼠标会看哪路信号先升高。\n反向滚动，先后顺序也会颠倒。",
            55,
            "还能做什么？",
        ),
        Frame("把音量调大！", 124, "用编码器做个音量旋钮。\n你还想用它控制什么？", 56, "动手试试"),
        Frame(
            "在线动手试试", 116, "到 MHHC 实验台试试旋转编码器。\n不用准备任何硬件。", 53, "MHHC 实验台"
        ),
        Frame(
            "来认识 MHHC",
            110,
            "我们是马来西亚硬件探索社群。\n有问题？来 Discord 问我们！",
            55,
            "加入 Discord",
        ),
    ),
    "ta": (
        Frame("மேலா,\nகீழா?", 128, "உருள் சக்கரம் சுழலும் திசை\nசுட்டிக்கு எப்படித் தெரியும்?", 50, "உள்ளே பார்ப்போம்"),
        Frame(
            "இதுதான்\nகுறியாக்கி",
            102,
            "சக்கரம் குறியாக்கியைச் சுழற்றும்.\nஅது A, B என இரு சமிக்ஞைகளைத் தரும்.",
            42,
            "சமிக்ஞைகள்",
        ),
        Frame("எது முதலில்?", 110, "முதலில் உயர்வது A அல்லது B?\nதிசை மாறினால் வரிசையும் மாறும்.", 46, "வேறு என்ன?"),
        Frame(
            "ஒலி கூடட்டும்!", 100, "குறியாக்கியால் ஒலியளவை மாற்றலாம்.\nவேறு எதைக் கட்டுப்படுத்தலாம்?", 42, "முயன்று பாருங்கள்"
        ),
        Frame("சோதிப்போம்!", 102, "குறியாக்கியை இணையத்தில் இயக்கலாம்.\nவன்பொருள் தேவையில்லை.", 42, "MHHC ஆய்வகக் களம்"),
        Frame(
            "இதுதான் MHHC",
            91,
            "மலேசிய வன்பொருள் ஆய்வுச் சமூகம்\nகேள்வியா? Discord இல் கேளுங்கள்.",
            44,
            "Discord இல் சேர",
        ),
    ),
}
