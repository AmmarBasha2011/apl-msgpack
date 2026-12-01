"""مولّد تلقائياً — مكتبة msgpack لـ APL.

ترميز MessagePack.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية msgpack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MSGPACK_FUNCS = {
    "ماسج_باك_باك": "msgpack.pack",
    "ماسج_باك_باكب": "msgpack.packb",
    "ماسج_باك_فالباك_باكير": "msgpack.fallback.Packer",
    "ماسج_باك_فالباك_باكير_باك": "msgpack.fallback.Packer.pack",
    "ماسج_باك_فالباك_باكير_باك_اري_هيدير": "msgpack.fallback.Packer.pack_array_header",
    "ماسج_باك_فالباك_باكير_باك_طبّق_أزواج": "msgpack.fallback.Packer.pack_map_pairs",
    "ماسج_باك_فالباك_باكير_باك_طبّق_هيدير": "msgpack.fallback.Packer.pack_map_header",
    "ماسج_باك_فالباك_باكير_باك_يكست_نوع": "msgpack.fallback.Packer.pack_ext_type",
    "ماسج_باك_فالباك_باكير_بايتات": "msgpack.fallback.Packer.bytes",
    "ماسج_باك_فالباك_باكير_جيتبوفير": "msgpack.fallback.Packer.getbuffer",
    "ماسج_باك_فالباك_باكير_ريسيت": "msgpack.fallback.Packer.reset",
    "ماسج_باك_فالباك_فروزينديكت": "msgpack.fallback.frozendict",
    "ماسج_باك_فالباك_نيوليست_هينت": "msgpack.fallback.newlist_hint",
    "ماسج_باك_فالباك_ونباكب": "msgpack.fallback.unpackb",
    "ماسج_باك_فالباك_ونباكير": "msgpack.fallback.Unpacker",
    "ماسج_باك_فالباك_ونباكير_اقرأ_اري_هيدير": "msgpack.fallback.Unpacker.read_array_header",
    "ماسج_باك_فالباك_ونباكير_اقرأ_بايتات": "msgpack.fallback.Unpacker.read_bytes",
    "ماسج_باك_فالباك_ونباكير_اقرأ_طبّق_هيدير": "msgpack.fallback.Unpacker.read_map_header",
    "ماسج_باك_فالباك_ونباكير_التالي": "msgpack.fallback.Unpacker.next",
    "ماسج_باك_فالباك_ونباكير_تيل": "msgpack.fallback.Unpacker.tell",
    "ماسج_باك_فالباك_ونباكير_سكيب": "msgpack.fallback.Unpacker.skip",
    "ماسج_باك_فالباك_ونباكير_فيد": "msgpack.fallback.Unpacker.feed",
    "ماسج_باك_فالباك_ونباكير_ونباك": "msgpack.fallback.Unpacker.unpack",
    "ماسج_باك_ونباك": "msgpack.unpack",
    "ماسج_باك_يكست_تيميستامب": "msgpack.ext.Timestamp",
    "ماسج_باك_يكست_تيميستامب_إلى_بايتات": "msgpack.ext.Timestamp.to_bytes",
    "ماسج_باك_يكست_تيميستامب_إلى_تاريخ_ووقت": "msgpack.ext.Timestamp.to_datetime",
    "ماسج_باك_يكست_تيميستامب_إلى_ونيكس": "msgpack.ext.Timestamp.to_unix",
    "ماسج_باك_يكست_تيميستامب_إلى_ونيكس_نانو": "msgpack.ext.Timestamp.to_unix_nano",
    "ماسج_باك_يكست_تيميستامب_فروم_بايتات": "msgpack.ext.Timestamp.from_bytes",
    "ماسج_باك_يكست_تيميستامب_فروم_تاريخ_ووقت": "msgpack.ext.Timestamp.from_datetime",
    "ماسج_باك_يكست_تيميستامب_فروم_ونيكس": "msgpack.ext.Timestamp.from_unix",
    "ماسج_باك_يكست_تيميستامب_فروم_ونيكس_نانو": "msgpack.ext.Timestamp.from_unix_nano",
    "ماسج_باك_يكست_يكست_نوع": "msgpack.ext.ExtType",
    "ماسج_باك_يكسيبتيونس_اوت_من_بيانات": "msgpack.exceptions.OutOfData",
    "ماسج_باك_يكسيبتيونس_بوفير_فول": "msgpack.exceptions.BufferFull",
    "ماسج_باك_يكسيبتيونس_ستاك_خطأ": "msgpack.exceptions.StackError",
    "ماسج_باك_يكسيبتيونس_فورمات_خطأ": "msgpack.exceptions.FormatError",
    "ماسج_باك_يكسيبتيونس_ونباك_استثناء": "msgpack.exceptions.UnpackException",
    "ماسج_باك_يكسيبتيونس_يكسترا_بيانات": "msgpack.exceptions.ExtraData",
}

MSGPACK_CONSTS = {
    "ماسج_باك_فالباك_EX_READ_ARRAY_هيدير": "msgpack.fallback.EX_READ_ARRAY_HEADER",
    "ماسج_باك_فالباك_EX_READ_MAP_هيدير": "msgpack.fallback.EX_READ_MAP_HEADER",
    "ماسج_باك_فالباك_EX_SKIP": "msgpack.fallback.EX_SKIP",
    "ماسج_باك_فالباك_EX_كونستروكت": "msgpack.fallback.EX_CONSTRUCT",
    "ماسج_باك_فالباك_TYPE_ARRAY": "msgpack.fallback.TYPE_ARRAY",
    "ماسج_باك_فالباك_TYPE_BIN": "msgpack.fallback.TYPE_BIN",
    "ماسج_باك_فالباك_TYPE_EXT": "msgpack.fallback.TYPE_EXT",
    "ماسج_باك_فالباك_TYPE_MAP": "msgpack.fallback.TYPE_MAP",
    "ماسج_باك_فالباك_TYPE_RAW": "msgpack.fallback.TYPE_RAW",
    "ماسج_باك_فالباك_TYPE_يميديات": "msgpack.fallback.TYPE_IMMEDIATE",
    "ماسج_باك_فالباك_افتراضي_ريكورس_LIMIT": "msgpack.fallback.DEFAULT_RECURSE_LIMIT",
}

IMPORT_MODULES = ['msgpack', 'msgpack.exceptions', 'msgpack.ext', 'msgpack.fallback']
IMPORT_CHECK = r"(?<![\w.])(?:msgpack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MSGPACK_HELP = [
    "# msgpack - ترميز MessagePack",
]

_MSGPACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _msgpack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MSGPACK_CONSTS:
        return MSGPACK_CONSTS[word]
    if word in MSGPACK_FUNCS:
        return MSGPACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MSGPACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MSGPACK_TOKEN.sub(_msgpack_replace, text)
