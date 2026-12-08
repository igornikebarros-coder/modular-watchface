#!/usr/bin/env python3
"""Gera app/src/main/res/raw/watchface.xml (Watch Face Format v2)."""
import os
OUT = os.path.join(os.path.dirname(__file__), "..", "app/src/main/res/raw/watchface.xml")

ACC = "[CONFIGURATION.cor.0]"
SYS = "SYNC_TO_DEVICE"
HIDE = '<Variant mode="AMBIENT" target="alpha" value="0"/>'

COLORS = [  # id, string, accent, dark tint for cards
    ("laranja", "#FFFF8A1F", "#FF1E1308"), ("ciano", "#FF4FD8F0", "#FF08191C"),
    ("verde", "#FF3EE07A", "#FF0A1A10"), ("rosa", "#FFFF4F7B", "#FF1E0A10"),
    ("roxo", "#FFB27CFF", "#FF150F1F"), ("amarelo", "#FFFFD23F", "#FF1E1A08"),
    ("vermelho", "#FFFF5245", "#FF1F0B09"), ("azul", "#FF3D8BFF", "#FF0A1220"),
    ("branco", "#FFF2F2F2", "#FF161616"),
]
FONTS = [("inter", "mg_inter", 74), ("condensed", "mg_condensed", 84),
         ("rounded", "mg_rounded", 76), ("mono", "mg_mono", 68)]

def text(x, y, w, h, expr, size, color="#FFFFFFFF", align="START", weight="NORMAL",
         family=SYS, upper=False, extra=""):
    tpl = f'<Template>%s<Parameter expression="{expr}"/></Template>'
    if upper:
        tpl = f"<Upper>{tpl}</Upper>"
    return (f'<PartText x="{x}" y="{y}" width="{w}" height="{h}">{extra}'
            f'<Text align="{align}" ellipsis="TRUE" maxLines="1">'
            f'<Font family="{family}" size="{size}" color="{color}" weight="{weight}">{tpl}</Font>'
            f'</Text></PartText>')

def img(x, y, w, h, res, tint=None):
    t = f' tintColor="{tint}"' if tint else ""
    return (f'<PartImage x="{x}" y="{y}" width="{w}" height="{h}"{t}>'
            f'<Image resource="{res}"/></PartImage>')

def frac(full):
    return (f"clamp(([COMPLICATION.RANGED_VALUE_VALUE] - [COMPLICATION.RANGED_VALUE_MIN]) / "
            f"([COMPLICATION.RANGED_VALUE_MAX] - [COMPLICATION.RANGED_VALUE_MIN]), 0, 1) * {full}")

def card(x, y, w, h, r, ambient_hide=True):
    v = HIDE if ambient_hide else ""
    return (f'<PartDraw x="{x}" y="{y}" width="{w}" height="{h}">{v}'
            f'<RoundRectangle x="0" y="0" width="{w}" height="{h}" cornerRadiusX="{r}" cornerRadiusY="{r}">'
            f'<Fill color="[CONFIGURATION.cor.1]"/><Stroke color="#33FFFFFF" thickness="1.5"/>'
            f'</RoundRectangle></PartDraw>')

# ---------------- slot grande (meio) ----------------
LX, LY, LW, LH = 45, 160, 360, 94
def large_slot():
    inner = LW - 32
    c = []
    c.append('<Complication type="LONG_TEXT">'
             + img(16, 14, 26, 26, "[COMPLICATION.MONOCHROMATIC_IMAGE]", ACC)
             + text(50, 10, inner - 34, 32, "[COMPLICATION.TITLE]", 22, ACC, weight="SEMI_BOLD", upper=True)
             + text(16, 46, inner, 40, "[COMPLICATION.TEXT]", 28, weight="MEDIUM")
             + '</Complication>')
    c.append('<Complication type="SHORT_TEXT">'
             + img(16, 14, 26, 26, "[COMPLICATION.MONOCHROMATIC_IMAGE]", ACC)
             + text(50, 10, inner - 34, 32, "[COMPLICATION.TITLE]", 22, ACC, weight="SEMI_BOLD", upper=True)
             + text(16, 44, inner, 44, "[COMPLICATION.TEXT]", 34, weight="SEMI_BOLD")
             + '</Complication>')
    c.append('<Complication type="RANGED_VALUE">'
             + img(16, 12, 26, 26, "[COMPLICATION.MONOCHROMATIC_IMAGE]", ACC)
             + text(50, 8, 150, 32, "[COMPLICATION.TITLE]", 22, ACC, weight="SEMI_BOLD", upper=True)
             + text(150, 8, inner - 134, 32, "[COMPLICATION.TEXT]", 26, align="END", weight="SEMI_BOLD")
             + f'<PartDraw x="16" y="56" width="{inner}" height="14">'
             + f'<RoundRectangle x="0" y="0" width="{inner}" height="14" cornerRadiusX="7" cornerRadiusY="7"><Fill color="#33FFFFFF"/></RoundRectangle>'
             + f'<RoundRectangle x="0" y="0" width="{inner}" height="14" cornerRadiusX="7" cornerRadiusY="7"><Fill color="{ACC}"/>'
             + f'<Transform target="width" value="clamp({frac(inner)}, 14, {inner})"/></RoundRectangle></PartDraw>'
             + '</Complication>')
    return (f'<ComplicationSlot slotId="0" name="grande" displayName="slot_grande" x="{LX}" y="{LY}" width="{LW}" height="{LH}" '
            f'supportedTypes="LONG_TEXT RANGED_VALUE SHORT_TEXT" isCustomizable="TRUE">'
            f'<DefaultProviderPolicy defaultSystemProvider="NEXT_EVENT" defaultSystemProviderType="LONG_TEXT"/>'
            f'<BoundingRoundBox x="0" y="0" width="{LW}" height="{LH}" cornerRadius="24"/>'
            + "".join(c) + '</ComplicationSlot>')

# ---------------- slots pequenos ----------------
SW, SH = 100, 78
SMALL = [(1, 62, "WATCH_BATTERY", "RANGED_VALUE"), (2, 175, "STEP_COUNT", "SHORT_TEXT"),
         (3, 288, "SUNRISE_SUNSET", "SHORT_TEXT")]
SY = 266
def small_slot(sid, x, prov, ptype):
    cx = SW // 2
    c = []
    c.append('<Complication type="SHORT_TEXT">'
             + img(cx - 13, 6, 26, 26, "[COMPLICATION.MONOCHROMATIC_IMAGE]", ACC)
             + text(4, 32, SW - 8, 28, "[COMPLICATION.TEXT]", 24, align="CENTER", weight="SEMI_BOLD")
             + text(4, 58, SW - 8, 18, "[COMPLICATION.TITLE]", 15, "#FF9A9A9A", align="CENTER")
             + '</Complication>')
    d = 50
    c.append('<Complication type="RANGED_VALUE">'
             + f'<PartDraw x="{cx - d//2 - 3}" y="3" width="{d + 6}" height="{d + 6}">'
             + f'<Arc centerX="{d//2 + 3}" centerY="{d//2 + 3}" width="{d}" height="{d}" startAngle="0" endAngle="360"><Stroke color="#33FFFFFF" thickness="5" cap="ROUND"/></Arc>'
             + f'<Arc centerX="{d//2 + 3}" centerY="{d//2 + 3}" width="{d}" height="{d}" startAngle="0" endAngle="360"><Stroke color="{ACC}" thickness="5" cap="ROUND"/>'
             + f'<Transform target="endAngle" value="{frac(360)}"/></Arc></PartDraw>'
             + img(cx - 11, 17, 22, 22, "[COMPLICATION.MONOCHROMATIC_IMAGE]", ACC)
             + text(4, 56, SW - 8, 22, "[COMPLICATION.TEXT]", 19, align="CENTER", weight="SEMI_BOLD")
             + '</Complication>')
    c.append('<Complication type="SMALL_IMAGE">' + img(cx - 24, 15, 48, 48, "[COMPLICATION.SMALL_IMAGE]") + '</Complication>')
    c.append('<Complication type="MONOCHROMATIC_IMAGE">' + img(cx - 20, 19, 40, 40, "[COMPLICATION.MONOCHROMATIC_IMAGE]", ACC) + '</Complication>')
    return (f'<ComplicationSlot slotId="{sid}" name="pequeno{sid}" displayName="slot_pequeno_{sid}" x="{x}" y="{SY}" width="{SW}" height="{SH}" '
            f'supportedTypes="SHORT_TEXT RANGED_VALUE SMALL_IMAGE MONOCHROMATIC_IMAGE" isCustomizable="TRUE">{HIDE}'
            f'<DefaultProviderPolicy defaultSystemProvider="{prov}" defaultSystemProviderType="{ptype}"/>'
            f'<BoundingRoundBox x="0" y="0" width="{SW}" height="{SH}" cornerRadius="22"/>'
            + "".join(c) + '</ComplicationSlot>')

# ---------------- atalhos ----------------
AD, AY = 54, 352
SHORTCUTS = [(4, 106), (5, 290)]
def shortcut_slot(sid, x):
    r = AD // 2
    c = ['<Complication type="SMALL_IMAGE">' + img(9, 9, 36, 36, "[COMPLICATION.SMALL_IMAGE]") + '</Complication>',
         '<Complication type="MONOCHROMATIC_IMAGE">' + img(13, 13, 28, 28, "[COMPLICATION.MONOCHROMATIC_IMAGE]", ACC) + '</Complication>',
         '<Complication type="SHORT_TEXT">' + img(16, 7, 22, 22, "[COMPLICATION.MONOCHROMATIC_IMAGE]", ACC) + text(3, 29, AD - 6, 18, "[COMPLICATION.TEXT]", 14, align="CENTER", weight="SEMI_BOLD") + '</Complication>',
         '<Complication type="EMPTY">' + text(2, 9, AD - 4, 34, "&quot;+&quot;", 28, "#FF777777", align="CENTER") + '</Complication>']
    return (f'<ComplicationSlot slotId="{sid}" name="atalho{sid}" displayName="slot_atalho_{sid - 3}" x="{x}" y="{AY}" width="{AD}" height="{AD}" '
            f'supportedTypes="SMALL_IMAGE MONOCHROMATIC_IMAGE SHORT_TEXT" isCustomizable="TRUE">{HIDE}'
            f'<DefaultProviderPolicy defaultSystemProvider="APP_SHORTCUT" defaultSystemProviderType="SMALL_IMAGE"/>'
            f'<BoundingOval x="0" y="0" width="{AD}" height="{AD}"/>'
            + "".join(c) + '</ComplicationSlot>')

def heart():
    x, w = 168, 114
    return (f'<Group name="batimentos" x="{x}" y="{AY}" width="{w}" height="{AD}">{HIDE}'
            f'<Launch target="HEALTH_HEART_RATE"/>'
            f'<ScreenReader stringId="a11y_batimentos"><Parameter expression="[HEART_RATE]"/></ScreenReader>'
            + card(0, 0, w, AD, 27, ambient_hide=False)
            + img(12, 15, 26, 24, "ic_heart")
            + '<Condition><Expressions><Expression name="temHr"><![CDATA[[HEART_RATE] > 0]]></Expression></Expressions>'
            + '<Compare expression="temHr">' + text(42, 9, 66, 36, "[HEART_RATE]", 28, align="CENTER", weight="SEMI_BOLD") + '</Compare>'
            + '<Default>' + text(42, 9, 66, 36, "&quot;--&quot;", 28, "#FF9A9A9A", align="CENTER", weight="SEMI_BOLD") + '</Default>'
            + '</Condition></Group>')

def clocks():
    opts = []
    for fid, fam, size in FONTS:
        opts.append(
            f'<ListOption id="{fid}"><Group name="relogio_{fid}" x="0" y="0" width="450" height="450">'
            f'<DigitalClock x="186" y="64" width="198" height="92">{HIDE}'
            f'<TimeText format="hh:mm" hourFormat="SYNC_TO_DEVICE" align="END" x="0" y="0" width="198" height="92">'
            f'<Font family="{fam}" size="{size}" color="{ACC}"/></TimeText></DigitalClock>'
            f'<DigitalClock x="186" y="64" width="198" height="92" alpha="0"><Variant mode="AMBIENT" target="alpha" value="255"/>'
            f'<TimeText format="hh:mm" hourFormat="SYNC_TO_DEVICE" align="END" x="0" y="0" width="198" height="92">'
            f'<Font family="{fam}" size="{size}" color="#FFC8C8C8"/></TimeText></DigitalClock>'
            f'</Group></ListOption>')
    return '<ListConfiguration id="fonte">' + "".join(opts) + '</ListConfiguration>'

def date_block():
    return ('<Group name="data" x="66" y="76" width="130" height="76">'
            + text(0, 0, 130, 32, "[DAY_OF_WEEK_S]", 24, ACC, weight="BOLD", upper=True)
            + '<PartText x="0" y="32" width="130" height="38"><Text align="START" ellipsis="TRUE" maxLines="1">'
              '<Font family="SYNC_TO_DEVICE" size="28" color="#FFFFFFFF" weight="SEMI_BOLD"><Upper><Template>%s %s'
              '<Parameter expression="[DAY]"/><Parameter expression="[MONTH_S]"/></Template></Upper></Font></Text></PartText>'
            + '</Group>')

def user_config():
    cols = "".join(f'<ColorOption id="{i}" displayName="cor_{n}" colors="{a} {d}"/>'
                   for i, (n, a, d) in enumerate(COLORS))
    fonts = "".join(f'<ListOption id="{fid}" displayName="fonte_{fid}"/>' for fid, _, _ in FONTS)
    return ('<UserConfigurations>'
            f'<ColorConfiguration id="cor" displayName="cfg_cor" defaultValue="0">{cols}</ColorConfiguration>'
            f'<ListConfiguration id="fonte" displayName="cfg_fonte" defaultValue="inter">{fonts}</ListConfiguration>'
            '</UserConfigurations>')

def build():
    bg = ('<Group name="cartoes" x="0" y="0" width="450" height="450">' + HIDE
          + card(LX, LY, LW, LH, 24, False)
          + "".join(card(x, SY, SW, SH, 22, False) for _, x, _, _ in SMALL)
          + "".join(f'<PartDraw x="{x}" y="{AY}" width="{AD}" height="{AD}"><Ellipse x="0" y="0" width="{AD}" height="{AD}">'
                    f'<Fill color="[CONFIGURATION.cor.1]"/><Stroke color="#33FFFFFF" thickness="1.5"/></Ellipse></PartDraw>'
                    for _, x in SHORTCUTS)
          + '</Group>')
    scene = ('<Scene backgroundColor="#FF000000">' + bg + date_block() + clocks()
             + large_slot() + "".join(small_slot(*s) for s in SMALL)
             + "".join(shortcut_slot(*s) for s in SHORTCUTS) + heart() + '</Scene>')
    xml = ('<?xml version="1.0" encoding="utf-8"?>\n'
           '<!-- Modular Glass - Watch Face Format v2. Gerado por tools/gen_watchface.py -->\n'
           '<WatchFace width="450" height="450">'
           '<Metadata key="CLOCK_TYPE" value="DIGITAL"/>'
           '<Metadata key="PREVIEW_TIME" value="10:08:32"/>'
           + user_config() + scene + '</WatchFace>\n')
    with open(OUT, "w") as f:
        f.write(xml)

if __name__ == "__main__":
    build()
    print("ok", os.path.abspath(OUT))
