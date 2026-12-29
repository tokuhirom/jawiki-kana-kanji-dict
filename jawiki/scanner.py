import re

# 閉じカッコを探す範囲の上限。読みとして使えるのは先頭付近だけなので、
# カッコの対応が崩れた行で毎回行末まで走査しないように打ち切る。
MAX_PAREN_SCAN_LENGTH = 1000


def scan_until_closing_paren(s, pos=0, start_level=1):
    """s[pos:] から対応する閉じカッコを探し、(続きの位置, カッコ内の文字列) を返す。"""
    level = start_level
    end = min(len(s), pos + MAX_PAREN_SCAN_LENGTH)
    for i in range(pos, end):
        if s[i] == "（" or s[i] == "(":
            level += 1
        elif s[i] == "）" or s[i] == ")":
            level -= 1
            if level == 0:
                return i + 1, s[pos:i]

    # 対応するカッコが見つからない場合でも、見た範囲を返す。位置は進めない。
    return pos, s[pos:end]


# {{読み仮名|'''漢字'''|かな}} のパターンを除去する
# （='''糞掃'''）
# '''漢字'''（ふりがな）
# 『'''漢字'''』（ふりがな）
# 『'''EX大衆'''（イーエックスたいしゅう）』
YOMI_PATTERN = re.compile(
    r"""\{\{読み仮名\|'''(.+?)'''\|([^|]+?)\|?(?:\{\{[^}]+\}\})?\}\}|'''([^']+)'''[^（』]|'''(.+?)'''（(.+?)(?:[）\)]|$)|『'''(.+?)'''』?（(.+?)(?:[）\)]|$)"""
)


def scan_words(s):
    pos = 0
    while m := YOMI_PATTERN.search(s, pos):
        pos = m.end()

        # {{読み仮名|'''漢字'''|かな}}
        if m[1] and m[2]:
            yield m[1], m[2]
            continue

        # （='''糞掃'''）
        if m[3]:
            continue

        # '''漢字'''（ふりがな）
        # 『'''漢字'''』（ふりがな）
        kanji, yomi = (m[4], m[5]) if m[4] else (m[6], m[7])
        if "（" in yomi:
            pos, ext_yomi = scan_until_closing_paren(s, pos, start_level=yomi.count("（"))
            yomi += "）" + ext_yomi
        yield kanji, yomi
