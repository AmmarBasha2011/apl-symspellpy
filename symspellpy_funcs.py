"""مولّد تلقائياً — مكتبة symspellpy لـ APL.

مكتبة symspellpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية symspellpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYMSPELLPY_FUNCS = {
    "سيمسبيلبي_بيكل_ميكسين_بيكل_ميكسين": "symspellpy.pickle_mixin.PickleMixin",
    "سيمسبيلبي_بيكل_ميكسين_بيكل_ميكسين_حمّل_بيكل": "symspellpy.pickle_mixin.PickleMixin.load_pickle",
    "سيمسبيلبي_بيكل_ميكسين_بيكل_ميكسين_ساف_بيكل": "symspellpy.pickle_mixin.PickleMixin.save_pickle",
    "سيمسبيلبي_سوجيست_عنصر_سوجيست_عنصر": "symspellpy.suggest_item.SuggestItem",
    "سيمسبيلبي_سوجيست_عنصر_سوجيست_عنصر_إنشاء_ويث_بروبابيليتي": "symspellpy.suggest_item.SuggestItem.create_with_probability",
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل": "symspellpy.symspellpy.SymSpell",
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل_إنشاء_ديكتيوناري": "symspellpy.symspellpy.SymSpell.create_dictionary",
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل_إنشاء_ديكتيوناري_ينتري": "symspellpy.symspellpy.SymSpell.create_dictionary_entry",
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل_احذف_ديكتيوناري_ينتري": "symspellpy.symspellpy.SymSpell.delete_dictionary_entry",
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل_حمّل_بيجرام_ديكتيوناري": "symspellpy.symspellpy.SymSpell.load_bigram_dictionary",
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل_حمّل_ديكتيوناري": "symspellpy.symspellpy.SymSpell.load_dictionary",
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل_كلمة_سيجمينتاتيون": "symspellpy.symspellpy.SymSpell.word_segmentation",
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل_لوكوب": "symspellpy.symspellpy.SymSpell.lookup",
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل_لوكوب_كومباوند": "symspellpy.symspellpy.SymSpell.lookup_compound",
    "سيمسبيلبي_فيربوسيتي_فيربوسيتي": "symspellpy.verbosity.Verbosity",
    "سيمسبيلبي_كومبوسيتيون_كومبوسيتيون": "symspellpy.composition.Composition",
    "سيمسبيلبي_كومبوسيتيون_كومبوسيتيون_إنشاء": "symspellpy.composition.Composition.create",
    "سيمسبيلبي_مجرد_ديستانك_كومبارير_مجرد_ديستانك_كومبارير": "symspellpy.abstract_distance_comparer.AbstractDistanceComparer",
    "سيمسبيلبي_مجرد_ديستانك_كومبارير_مجرد_ديستانك_كومبارير_ديستانك": "symspellpy.abstract_distance_comparer.AbstractDistanceComparer.distance",
    "سيمسبيلبي_هيلبيرس_إلى_سيميلاريتي": "symspellpy.helpers.to_similarity",
    "سيمسبيلبي_هيلبيرس_بارس_كلمات": "symspellpy.helpers.parse_words",
    "سيمسبيلبي_هيلبيرس_تري_بارس_صحيح_64": "symspellpy.helpers.try_parse_int64",
    "سيمسبيلبي_هيلبيرس_قاموس_IO": "symspellpy.helpers.DictIO",
    "سيمسبيلبي_هيلبيرس_كاس_ترانسفير_سيميلار": "symspellpy.helpers.case_transfer_similar",
    "سيمسبيلبي_هيلبيرس_كاس_ترانسفير_ماتشينج": "symspellpy.helpers.case_transfer_matching",
    "سيمسبيلبي_هيلبيرس_هل_اكرونيم": "symspellpy.helpers.is_acronym",
    "سيمسبيلبي_هيلبيرس_ينكريمينت_عدد": "symspellpy.helpers.increment_count",
    "سيمسبيلبي_يديتديستانك_داميراو_وسا": "symspellpy.editdistance.DamerauOsa",
    "سيمسبيلبي_يديتديستانك_داميراو_وسا_ديستانك": "symspellpy.editdistance.DamerauOsa.distance",
    "سيمسبيلبي_يديتديستانك_داميراو_وسا_فاست": "symspellpy.editdistance.DamerauOsaFast",
    "سيمسبيلبي_يديتديستانك_داميراو_وسا_فاست_ديستانك": "symspellpy.editdistance.DamerauOsaFast.distance",
    "سيمسبيلبي_يديتديستانك_ديستانك_الجوريثم": "symspellpy.editdistance.DistanceAlgorithm",
    "سيمسبيلبي_يديتديستانك_ليفينشتين": "symspellpy.editdistance.Levenshtein",
    "سيمسبيلبي_يديتديستانك_ليفينشتين_ديستانك": "symspellpy.editdistance.Levenshtein.distance",
    "سيمسبيلبي_يديتديستانك_ليفينشتين_فاست": "symspellpy.editdistance.LevenshteinFast",
    "سيمسبيلبي_يديتديستانك_ليفينشتين_فاست_ديستانك": "symspellpy.editdistance.LevenshteinFast.distance",
    "سيمسبيلبي_يديتديستانك_يديت_ديستانك": "symspellpy.editdistance.EditDistance",
    "سيمسبيلبي_يديتديستانك_يديت_ديستانك_كومبار": "symspellpy.editdistance.EditDistance.compare",
}

SYMSPELLPY_CONSTS = {
    "سيمسبيلبي_سيمسبيلبي_سيم_سبيل_N": "symspellpy.symspellpy.SymSpell.N",
    "سيمسبيلبي_يديتديستانك_TYPE_تشيكينج": "symspellpy.editdistance.TYPE_CHECKING",
}

IMPORT_MODULES = ['symspellpy', 'symspellpy.abstract_distance_comparer', 'symspellpy.composition', 'symspellpy.editdistance', 'symspellpy.helpers', 'symspellpy.pickle_mixin', 'symspellpy.suggest_item', 'symspellpy.symspellpy', 'symspellpy.verbosity']
IMPORT_CHECK = r"(?<![\w.])(?:symspellpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYMSPELLPY_HELP = [
    "# symspellpy - مكتبة symspellpy للغة APL",
]

_SYMSPELLPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _symspellpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYMSPELLPY_CONSTS:
        return SYMSPELLPY_CONSTS[word]
    if word in SYMSPELLPY_FUNCS:
        return SYMSPELLPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYMSPELLPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYMSPELLPY_TOKEN.sub(_symspellpy_replace, text)
